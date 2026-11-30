/**
 * NCERT Gyata - Three.js 3D Simulation & Scene Helper
 * Provides rapid canvas initialization, responsive resizing, orbit controls, and animation loops.
 */

(function () {
  const THREE_CDN = "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js";
  const ORBIT_CDN = "https://cdn.jsdelivr.net/npm/three@0.128.0/examples/js/controls/OrbitControls.js";

  class ThreeHelper {
    async loadThree() {
      if (window.THREE && window.THREE.OrbitControls) return;

      return new Promise((resolve, reject) => {
        if (!window.THREE) {
          const script = document.createElement("script");
          script.src = THREE_CDN;
          script.onload = () => {
            const orbitScript = document.createElement("script");
            orbitScript.src = ORBIT_CDN;
            orbitScript.onload = () => resolve();
            orbitScript.onerror = reject;
            document.head.appendChild(orbitScript);
          };
          script.onerror = reject;
          document.head.appendChild(script);
        } else if (!window.THREE.OrbitControls) {
          const orbitScript = document.createElement("script");
          orbitScript.src = ORBIT_CDN;
          orbitScript.onload = () => resolve();
          orbitScript.onerror = reject;
          document.head.appendChild(orbitScript);
        } else {
          resolve();
        }
      });
    }

    createScene(containerId, options = {}) {
      const container = document.getElementById(containerId);
      if (!container) throw new Error(`Container #${containerId} not found`);

      const width = container.clientWidth || 800;
      const height = container.clientHeight || 450;

      // 1. Scene
      const scene = new THREE.Scene();
      scene.background = new THREE.Color(options.background || 0x070b14);

      // 2. Camera
      const camera = new THREE.PerspectiveCamera(
        options.fov || 50,
        width / height,
        options.near || 0.1,
        options.far || 1000
      );
      camera.position.set(
        options.cameraPos?.x || 0,
        options.cameraPos?.y || 5,
        options.cameraPos?.z || 15
      );

      // 3. Renderer
      const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
      renderer.setSize(width, height);
      renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
      renderer.shadowMap.enabled = true;
      container.innerHTML = '';
      container.appendChild(renderer.domElement);

      // 4. Controls
      let controls = null;
      if (window.THREE.OrbitControls && options.enableControls !== false) {
        controls = new THREE.OrbitControls(camera, renderer.domElement);
        controls.enableDamping = true;
        controls.dampingFactor = 0.05;
        controls.maxDistance = options.maxDist || 100;
        controls.minDistance = options.minDist || 2;
      }

      // 5. Default Lighting
      const ambient = new THREE.AmbientLight(0xffffff, options.ambientIntensity || 0.4);
      scene.add(ambient);

      const dirLight = new THREE.DirectionalLight(0xffffff, options.dirLightIntensity || 0.8);
      dirLight.position.set(10, 20, 10);
      scene.add(dirLight);

      // 6. Responsive Resize
      const resizeHandler = () => {
        const w = container.clientWidth;
        const h = container.clientHeight;
        camera.aspect = w / h;
        camera.updateProjectionMatrix();
        renderer.setSize(w, h);
      };
      window.addEventListener('resize', resizeHandler);

      return {
        scene,
        camera,
        renderer,
        controls,
        container,
        destroy: () => {
          window.removeEventListener('resize', resizeHandler);
          renderer.dispose();
          container.innerHTML = '';
        }
      };
    }
  }

  window.GyataThree = new ThreeHelper();
})();
