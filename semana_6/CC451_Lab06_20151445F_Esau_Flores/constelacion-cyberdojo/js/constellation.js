// constellation.js - Espiral temporal 3D: geometría con D3 (escalas) y render con Three.js.
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import * as d3 from 'd3';
import { CATEGORIAS, ESPIRAL } from './data.js';

const AÑO_ORIGEN = ESPIRAL.origen;
const AÑO_FIN = ESPIRAL.fin;
const AÑOS_VUELTA = ESPIRAL.añosPorVuelta;
const DISTANCIA_REVELADO = 42;   // a menos de esta distancia de la cámara se ven las conexiones
const VISTA_INICIAL = new THREE.Vector3(0, -38, 78);

// Escalas D3: año -> vueltas (una vuelta cada AÑOS_VUELTA), importancia -> radio, categoría -> color y profundidad
const vueltas = d3.scaleLinear().domain([AÑO_ORIGEN, AÑO_ORIGEN + AÑOS_VUELTA]).range([0, 1]);
const radioNodo = d3.scaleSqrt().domain([1, 10]).range([0.45, 1.5]);
const colorCategoria = d3.scaleOrdinal(CATEGORIAS.map(c => c.id), CATEGORIAS.map(c => c.color));
const profundidad = d3.scalePoint(CATEGORIAS.map(c => c.id), [-12, 12]);

const nodoVertex = /* glsl */`
  varying vec3 vNormal;
  void main() {
    vNormal = normalize(normalMatrix * normal);
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }`;

const nodoFragment = /* glsl */`
  uniform float time;
  uniform float fase;
  uniform vec3 baseColor;
  uniform float intensity;
  uniform float resalte;
  varying vec3 vNormal;
  void main() {
    float pulso = sin(time * 2.0 + fase) * 0.12 + 0.88;
    float borde = pow(1.0 - abs(dot(vNormal, vec3(0.0, 0.0, 1.0))), 2.0);
    vec3 color = baseColor * intensity * pulso + baseColor * borde * 0.8 + vec3(resalte * 0.35);
    gl_FragColor = vec4(color, 0.95);
  }`;

const lineaVertex = /* glsl */`
  attribute float progreso;
  varying float vProgreso;
  void main() {
    vProgreso = progreso;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }`;

// Trazos que fluyen del origen al destino: la dirección de la causa se ve en el movimiento
const lineaFragment = /* glsl */`
  uniform float time;
  uniform float opacidad;
  uniform vec3 color;
  varying float vProgreso;
  void main() {
    float d = fract(vProgreso * 6.0 - time * 0.5);
    float trazo = smoothstep(0.0, 0.12, d) * (1.0 - smoothstep(0.45, 0.6, d));
    gl_FragColor = vec4(color, opacidad * mix(0.22, 1.0, trazo));
  }`;

function texturaHalo() {
  const c = document.createElement('canvas');
  c.width = c.height = 128;
  const g = c.getContext('2d');
  const grad = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  grad.addColorStop(0, 'rgba(255,255,255,0.9)');
  grad.addColorStop(0.25, 'rgba(255,255,255,0.35)');
  grad.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = grad;
  g.fillRect(0, 0, 128, 128);
  return new THREE.CanvasTexture(c);
}

function texturaAnillo() {
  const c = document.createElement('canvas');
  c.width = c.height = 128;
  const g = c.getContext('2d');
  g.strokeStyle = '#ffffff';
  g.lineWidth = 7;
  g.beginPath();
  g.arc(64, 64, 56, 0, Math.PI * 2);
  g.stroke();
  return new THREE.CanvasTexture(c);
}

function textoSprite(texto, color = '#a3a1b8') {
  const c = document.createElement('canvas');
  c.width = 256; c.height = 64;
  const g = c.getContext('2d');
  g.font = '500 34px Segoe UI, sans-serif';
  g.fillStyle = color;
  g.textAlign = 'center';
  g.textBaseline = 'middle';
  g.fillText(texto, 128, 32);
  const sprite = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), transparent: true, depthWrite: false }));
  sprite.scale.set(10, 2.5, 1);
  return sprite;
}

export class ConstellationSpiral {
  constructor(container) {
    this.container = container;
    const { clientWidth: w, clientHeight: h } = container;
    this.scene = new THREE.Scene();
    // Fondo opaco: con lienzo transparente el brillo aditivo de los halos no se ve sobre la página
    this.scene.background = new THREE.Color(0x070917);
    this.camera = new THREE.PerspectiveCamera(55, w / h, 0.1, 1000);
    this.camera.position.copy(VISTA_INICIAL);
    this.renderer = new THREE.WebGLRenderer({ antialias: true, preserveDrawingBuffer: true });
    this.renderer.setSize(w, h);
    this.renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
    container.appendChild(this.renderer.domElement);

    this.controls = new OrbitControls(this.camera, this.renderer.domElement);
    this.controls.enableDamping = true;
    this.controls.minDistance = 6;
    this.controls.maxDistance = 160;
    this.controls.addEventListener('start', () => { this.vuelo = null; });   // el usuario toma el control

    this.nodes = [];
    this.connections = [];
    this.mostrarTodas = false;
    this.resaltado = null;
    this.vuelo = null;
    this.raycaster = new THREE.Raycaster();
    this.halo = texturaHalo();
    this.anillo = texturaAnillo();
    this.reloj = new THREE.Clock();

    this.agregarEstrellas();
    this.agregarGuiaEspiral();
    window.addEventListener('resize', () => this.redimensionar());
  }

  historicalTo3D(año, categoria) {
    const c = vueltas(año);
    const angulo = c * 2 * Math.PI;
    const r = 8 * Math.exp(0.32 * c);
    return new THREE.Vector3(r * Math.cos(angulo), r * Math.sin(angulo), profundidad(categoria) ?? 0);
  }

  agregarEstrellas() {
    const pos = d3.range(1500).flatMap(() => {
      const v = new THREE.Vector3().randomDirection().multiplyScalar(d3.randomUniform(220, 420)());
      return [v.x, v.y, v.z];
    });
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.Float32BufferAttribute(pos, 3));
    this.scene.add(new THREE.Points(geo, new THREE.PointsMaterial({ color: 0x8890b5, size: 0.9, sizeAttenuation: true })));
  }

  agregarGuiaEspiral() {
    const puntos = d3.range(AÑO_ORIGEN, AÑO_FIN + 0.5, 0.5).map(a => {
      const p = this.historicalTo3D(a, null);
      p.z = 0;
      return p;
    });
    const geo = new THREE.BufferGeometry().setFromPoints(puntos);
    this.scene.add(new THREE.Line(geo, new THREE.LineBasicMaterial({ color: 0x5a6190, transparent: true, opacity: 0.45 })));
    d3.range(AÑO_ORIGEN + AÑOS_VUELTA, AÑO_FIN + 1, AÑOS_VUELTA).forEach(a => {
      const etiqueta = textoSprite(String(a));
      const p = this.historicalTo3D(a, null);
      etiqueta.position.set(p.x + 4, p.y - 1.5, 0);
      this.scene.add(etiqueta);
    });
  }

  addNode(evento) {
    const pos = this.historicalTo3D(evento.año, evento.categoria);
    const color = new THREE.Color(colorCategoria(evento.categoria));
    const radio = radioNodo(evento.importancia);
    const material = new THREE.ShaderMaterial({
      vertexShader: nodoVertex,
      fragmentShader: nodoFragment,
      uniforms: {
        time: { value: 0 },
        fase: { value: Math.random() * 6.28 },
        baseColor: { value: color },
        intensity: { value: 0.7 + evento.importancia * 0.05 },
        resalte: { value: 0 }
      },
      transparent: true
    });
    const mesh = new THREE.Mesh(new THREE.SphereGeometry(radio, 32, 32), material);
    mesh.position.copy(pos);
    mesh.userData = { ...evento, uniforms: material.uniforms };

    const halo = new THREE.Sprite(new THREE.SpriteMaterial({
      map: this.halo, color, transparent: true, opacity: 0.55,
      blending: THREE.AdditiveBlending, depthWrite: false
    }));
    halo.scale.setScalar(radio * 5.5);
    halo.raycast = () => {};       // el halo no captura clics
    mesh.add(halo);

    if (evento.personaje) {         // anillo: este nodo tiene una voz con la que se puede conversar
      const anillo = new THREE.Sprite(new THREE.SpriteMaterial({ map: this.anillo, transparent: true, depthWrite: false }));
      anillo.scale.setScalar(radio * 2.9);
      anillo.raycast = () => {};
      mesh.add(anillo);
    }

    // Hilo hasta la guía de la espiral, para leer el año aunque el nodo esté en otro plano
    const base = pos.clone(); base.z = 0;
    const hilo = new THREE.Line(new THREE.BufferGeometry().setFromPoints([base, pos]),
      new THREE.LineDashedMaterial({ color, dashSize: 0.4, gapSize: 0.4, transparent: true, opacity: 0.35 }));
    hilo.computeLineDistances();
    this.scene.add(hilo);
    mesh.userData.hilo = hilo;

    this.scene.add(mesh);
    this.nodes.push(mesh);
    return mesh;
  }

  addCausalConnections(conexiones) {
    conexiones.forEach(c => {
      const source = this.nodes.find(n => n.userData.id === c.origen);
      const target = this.nodes.find(n => n.userData.id === c.destino);
      if (!source || !target) {
        console.warn('Conexión con nodo inexistente:', c);
        return;
      }
      const mesh = this.createConnectionCurve(source, target);
      this.scene.add(mesh);
      this.connections.push({ source, target, mesh, razon: c.razon });
    });
  }

  createConnectionCurve(a, b) {
    const inicio = a.position.clone();
    const fin = b.position.clone();
    const medio = inicio.clone().add(fin).multiplyScalar(0.5);
    medio.add(medio.clone().setZ(0).normalize().multiplyScalar(4));   // arco hacia afuera
    medio.z += 7;                                                    // y hacia el observador
    const puntos = new THREE.QuadraticBezierCurve3(inicio, medio, fin).getPoints(80);
    const geo = new THREE.BufferGeometry().setFromPoints(puntos);
    geo.setAttribute('progreso', new THREE.Float32BufferAttribute(puntos.map((_, i) => i / (puntos.length - 1)), 1));
    const material = new THREE.ShaderMaterial({
      vertexShader: lineaVertex,
      fragmentShader: lineaFragment,
      uniforms: { time: { value: 0 }, opacidad: { value: 0 }, color: { value: a.userData.uniforms.baseColor.value.clone().lerp(new THREE.Color(0xffffff), 0.35) } },
      transparent: true,
      depthWrite: false,
      blending: THREE.AdditiveBlending
    });
    return new THREE.Line(geo, material);
  }

  // Opacidad objetivo de cada conexión: modo "todas", nodo resaltado o cercanía de la cámara
  updateConnectionsByZoom() {
    const cam = this.camera.position;
    this.connections.forEach(conn => {
      let objetivo = 0;
      const visibles = conn.source.visible && conn.target.visible;
      if (visibles) {
        if (this.mostrarTodas) objetivo = 0.85;
        else {
          const d = Math.min(conn.source.position.distanceTo(cam), conn.target.position.distanceTo(cam));
          objetivo = THREE.MathUtils.clamp((DISTANCIA_REVELADO - d) / 14, 0, 1) * 0.9;
        }
        if (this.resaltado && (conn.source === this.resaltado || conn.target === this.resaltado)) objetivo = 1;
      }
      const u = conn.mesh.material.uniforms.opacidad;
      u.value += (objetivo - u.value) * 0.12;
      conn.mesh.visible = u.value > 0.01;
    });
  }

  setCategoriasVisibles(ids) {
    this.nodes.forEach(n => {
      n.visible = ids.has(n.userData.categoria);
      n.userData.hilo.visible = n.visible;
    });
  }

  resaltar(nodo) {
    if (this.resaltado) this.resaltado.userData.uniforms.resalte.value = 0;
    this.resaltado = nodo;
    if (nodo) nodo.userData.uniforms.resalte.value = 1;
  }

  pick(clientX, clientY) {
    const rect = this.renderer.domElement.getBoundingClientRect();
    const mouse = new THREE.Vector2(((clientX - rect.left) / rect.width) * 2 - 1, -((clientY - rect.top) / rect.height) * 2 + 1);
    this.raycaster.setFromCamera(mouse, this.camera);
    const hit = this.raycaster.intersectObjects(this.nodes.filter(n => n.visible), false)[0];
    return hit ? hit.object : null;
  }

  // Vuelo suave de cámara hacia un nodo (o a la vista inicial si no se pasa nodo)
  volarA(nodo) {
    const destinoTarget = nodo ? nodo.position.clone() : new THREE.Vector3();
    const destinoCam = nodo
      ? nodo.position.clone().add(nodo.position.clone().setZ(0).normalize().multiplyScalar(6)).add(new THREE.Vector3(0, -12, 24))
      : VISTA_INICIAL.clone();
    this.vuelo = { destinoTarget, destinoCam };
  }

  conexionesDe(nodo) {
    return this.connections.filter(c => c.source === nodo || c.target === nodo);
  }

  animate(alCuadro) {
    this.renderer.setAnimationLoop(() => {
      const t = this.reloj.getElapsedTime();
      this.nodes.forEach(n => { n.userData.uniforms.time.value = t; });
      this.connections.forEach(c => { c.mesh.material.uniforms.time.value = t; });
      if (this.vuelo) {
        this.controls.target.lerp(this.vuelo.destinoTarget, 0.08);
        this.camera.position.lerp(this.vuelo.destinoCam, 0.08);
        if (this.camera.position.distanceTo(this.vuelo.destinoCam) < 0.2) this.vuelo = null;
      }
      this.updateConnectionsByZoom();
      this.controls.update();
      alCuadro?.();
      this.renderer.render(this.scene, this.camera);
    });
  }

  redimensionar() {
    const { clientWidth: w, clientHeight: h } = this.container;
    this.camera.aspect = w / h;
    this.camera.updateProjectionMatrix();
    this.renderer.setSize(w, h);
  }
}

export { colorCategoria };
