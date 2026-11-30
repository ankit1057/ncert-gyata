/**
 * NCERT Gyata - In-Browser Python Runtime (Pyodide WebAssembly Engine)
 * Runs real CPython in the browser with stdout/stderr redirection and assertion testing.
 */

(function () {
  const PYODIDE_CDN = "https://cdn.jsdelivr.net/pyodide/v0.26.2/full/pyodide.js";

  class PyodideManager {
    constructor() {
      this.pyodide = null;
      this.isLoading = false;
      this.isReady = false;
      this.loadPromise = null;
    }

    async init(statusCallback) {
      if (this.isReady) return this.pyodide;
      if (this.loadPromise) return this.loadPromise;

      this.isLoading = true;
      if (statusCallback) statusCallback("⚡ Initializing WebAssembly Python engine...");

      this.loadPromise = new Promise((resolve, reject) => {
        // Load pyodide.js script if not present
        if (!window.loadPyodide) {
          const script = document.createElement("script");
          script.src = PYODIDE_CDN;
          script.onload = async () => {
            try {
              if (statusCallback) statusCallback("📦 Loading CPython WebAssembly binaries...");
              this.pyodide = await window.loadPyodide({
                indexURL: "https://cdn.jsdelivr.net/pyodide/v0.26.2/full/"
              });
              this.isReady = true;
              this.isLoading = false;
              if (statusCallback) statusCallback("✅ Python engine ready!");
              resolve(this.pyodide);
            } catch (err) {
              this.isLoading = false;
              reject(err);
            }
          };
          script.onerror = (e) => {
            this.isLoading = false;
            reject(new Error("Failed to load Pyodide script from CDN"));
          };
          document.head.appendChild(script);
        } else {
          window.loadPyodide({
            indexURL: "https://cdn.jsdelivr.net/pyodide/v0.26.2/full/"
          }).then(py => {
            this.pyodide = py;
            this.isReady = true;
            this.isLoading = false;
            resolve(py);
          }).catch(reject);
        }
      });

      return this.loadPromise;
    }

    async runCode(code, outputElement, statusCallback) {
      const startTime = performance.now();
      try {
        if (!this.isReady) {
          await this.init(statusCallback);
        }

        if (statusCallback) statusCallback("⏳ Running code...");

        // Setup IO redirection inside Python
        const wrappedCode = `
import sys
import io
import math
import random

_sys_stdout = io.StringIO()
_sys_stderr = io.StringIO()
sys.stdout = _sys_stdout
sys.stderr = _sys_stderr

try:
${code.split('\\n').map(line => '    ' + line).join('\\n')}
except Exception as _e:
    import traceback
    traceback.print_exc(file=_sys_stderr)

_out_str = _sys_stdout.getvalue()
_err_str = _sys_stderr.getvalue()
`;

        await this.pyodide.runPythonAsync(wrappedCode);

        const stdout = this.pyodide.globals.get('_out_str');
        const stderr = this.pyodide.globals.get('_err_str');
        const duration = ((performance.now() - startTime) / 1000).toFixed(2);

        if (outputElement) {
          outputElement.innerHTML = '';
          if (stdout) {
            const outDiv = document.createElement('div');
            outDiv.className = 'stdout';
            outDiv.textContent = stdout;
            outputElement.appendChild(outDiv);
          }
          if (stderr) {
            const errDiv = document.createElement('div');
            errDiv.className = 'stderr';
            errDiv.textContent = stderr;
            outputElement.appendChild(errDiv);
          }
          if (!stdout && !stderr) {
            const emptyDiv = document.createElement('div');
            emptyDiv.className = 'stdout';
            emptyDiv.textContent = `[Process finished in ${duration}s with no output]`;
            outputElement.appendChild(emptyDiv);
          }
        }

        if (window.GyataState) {
          window.GyataState.unlockBadge('pyodide_pioneer');
        }

        return { stdout, stderr, success: !stderr, duration };
      } catch (err) {
        console.error("Pyodide execution error:", err);
        const duration = ((performance.now() - startTime) / 1000).toFixed(2);
        if (outputElement) {
          outputElement.innerHTML = `<div class="stderr">${err.message}</div>`;
        }
        return { stdout: '', stderr: err.message, success: false, duration };
      }
    }
  }

  window.GyataPyodide = new PyodideManager();
})();
