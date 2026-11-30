/**
 * NCERT Gyata - In-Browser Python Runtime (Pyodide WebAssembly Engine)
 * Runs real CPython in the browser with reliable stdout/stderr capture without altering code indentation.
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
        const onScriptReady = async () => {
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

        if (!window.loadPyodide) {
          const script = document.createElement("script");
          script.src = PYODIDE_CDN;
          script.onload = onScriptReady;
          script.onerror = (e) => {
            this.isLoading = false;
            reject(new Error("Failed to load Pyodide script from CDN"));
          };
          document.head.appendChild(script);
        } else {
          onScriptReady();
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

        // Setup IO redirection in Python without wrapping or indenting user code
        await this.pyodide.runPythonAsync(`
import sys
import io

if not hasattr(sys, '_orig_stdout'):
    sys._orig_stdout = sys.stdout
    sys._orig_stderr = sys.stderr

_sys_stdout = io.StringIO()
_sys_stderr = io.StringIO()
sys.stdout = _sys_stdout
sys.stderr = _sys_stderr
`);

        let execError = null;
        try {
          // Execute user code directly at top-level module scope
          await this.pyodide.runPythonAsync(code);
        } catch (err) {
          execError = err;
        }

        // Restore stdout/stderr and fetch output strings
        await this.pyodide.runPythonAsync(`
sys.stdout = sys._orig_stdout
sys.stderr = sys._orig_stderr
_captured_stdout = _sys_stdout.getvalue()
_captured_stderr = _sys_stderr.getvalue()
`);

        let stdout = this.pyodide.globals.get('_captured_stdout') || '';
        let stderr = this.pyodide.globals.get('_captured_stderr') || '';

        if (execError) {
          const errMsg = execError.message || String(execError);
          stderr = (stderr ? stderr + '\n' : '') + errMsg;
        }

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
          outputElement.innerHTML = `<div class="stderr">${err.message || String(err)}</div>`;
        }
        return { stdout: '', stderr: err.message || String(err), success: false, duration };
      }
    }
  }

  window.GyataPyodide = new PyodideManager();

  // Automatic wiring for any lesson page containing editor & run button
  document.addEventListener('DOMContentLoaded', () => {
    const btn = document.getElementById('run-py-btn');
    const codeArea = document.getElementById('py-code');
    const output = document.getElementById('py-output');

    if (btn && codeArea && output) {
      btn.addEventListener('click', async () => {
        const code = codeArea.value;
        const originalText = btn.textContent;
        btn.textContent = '⏳ Running...';
        btn.disabled = true;

        output.innerHTML = '<span class="pyodide-status">⚡ Executing in WebAssembly CPython...</span>';

        const res = await window.GyataPyodide.runCode(code, output, (status) => {
          output.innerHTML = `<span class="pyodide-status">${status}</span>`;
        });

        btn.textContent = originalText;
        btn.disabled = false;
        if (res.success && window.GyataAudio) {
          window.GyataAudio.playQuestComplete();
        }
      });
    }
  });
})();
