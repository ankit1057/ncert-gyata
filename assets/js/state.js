/**
 * NCERT Gyata - State Management & Browser LocalStorage Engine
 * Tracks: XP, Levels, Streaks, Chapter Completion, Badges, and Quiz Scores.
 */

(function () {
  const STORAGE_KEY = 'ncert_gyata_state_v1';

  const DEFAULT_STATE = {
    xp: 0,
    level: 1,
    streak: 1,
    lastActiveDate: new Date().toISOString().split('T')[0],
    completedModules: [],
    completedLabs: [],
    unlockedBadges: ['recruit'],
    quizResults: {},
    lastVisitedLesson: null,
    settings: {
      sound: true,
      theme: 'dark',
      language: 'en'
    }
  };

  const BADGE_DEFINITIONS = [
    { id: 'recruit', name: 'Gyata Recruit', icon: '🌱', desc: 'Started your NCERT journey' },
    { id: 'pyodide_pioneer', name: 'Code Alchemist', icon: '🐍', desc: 'Executed your first in-browser Python experiment' },
    { id: 'dimension_bender', name: '3D Explorer', icon: '🪐', desc: 'Interacted with a 3D simulation lab' },
    { id: 'streak_3', name: 'Curious Mind', icon: '🔥', desc: 'Maintained a 3-day learning streak' },
    { id: 'math_tamer', name: 'Axiom Master', icon: '📐', desc: 'Completed 3 Mathematics modules' },
    { id: 'quantum_leap', name: 'Atom Smasher', icon: '⚛️', desc: 'Completed Physics or Chemistry 3D lab' },
    { id: 'civic_guardian', name: 'Constitution Pilot', icon: '⚖️', desc: 'Balanced the Federalism Power Scale' },
    { id: 'boss_slayer', name: 'Boss Conqueror', icon: '🏆', desc: 'Scored 100% on a Chapter Boss Challenge' },
    { id: 'param_gyani', name: 'Param Gyani', icon: '🌟', desc: 'Reached 1,500 total XP' }
  ];

  class GyataStateManager {
    constructor() {
      this.state = this.loadState();
      this.checkStreak();
      this.applyTheme();
    }

    loadState() {
      try {
        const raw = localStorage.getItem(STORAGE_KEY);
        if (!raw) return { ...DEFAULT_STATE };
        const parsed = JSON.parse(raw);
        return { ...DEFAULT_STATE, ...parsed };
      } catch (e) {
        console.error('Failed to load Gyata state:', e);
        return { ...DEFAULT_STATE };
      }
    }

    saveState() {
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify(this.state));
        this.emitChange();
      } catch (e) {
        console.error('Failed to save Gyata state:', e);
      }
    }

    checkStreak() {
      const today = new Date().toISOString().split('T')[0];
      const last = this.state.lastActiveDate;

      if (!last) {
        this.state.streak = 1;
        this.state.lastActiveDate = today;
        this.saveState();
        return;
      }

      if (last === today) return; // already active today

      const yesterday = new Date();
      yesterday.setDate(yesterday.getDate() - 1);
      const yesterdayStr = yesterday.toISOString().split('T')[0];

      if (last === yesterdayStr) {
        this.state.streak += 1;
        if (this.state.streak >= 3) {
          this.unlockBadge('streak_3');
        }
      } else {
        // missed days
        this.state.streak = 1;
      }

      this.state.lastActiveDate = today;
      this.saveState();
    }

    calculateLevel(xp) {
      // 0 XP = Level 1, 100 XP = Level 2, 400 XP = Level 3, 900 XP = Level 4...
      return Math.floor(Math.sqrt(xp / 100)) + 1;
    }

    addXP(amount, reason = '') {
      if (!amount || amount <= 0) return;
      
      const oldLevel = this.calculateLevel(this.state.xp);
      this.state.xp += amount;
      const newLevel = this.calculateLevel(this.state.xp);
      this.state.level = newLevel;

      if (this.state.xp >= 1500) {
        this.unlockBadge('param_gyani');
      }

      this.saveState();

      // Show toast
      this.showXPToast(amount, reason);

      // Play audio
      if (window.GyataAudio) {
        window.GyataAudio.playXpGain();
      }

      // Check level up
      if (newLevel > oldLevel) {
        if (window.GyataAudio) window.GyataAudio.playLevelUp();
        window.dispatchEvent(new CustomEvent('gyata:level-up', {
          detail: { oldLevel, newLevel, xp: this.state.xp }
        }));
      }

      window.dispatchEvent(new CustomEvent('gyata:xp-gain', {
        detail: { amount, reason, totalXp: this.state.xp, level: newLevel }
      }));
    }

    completeModule(moduleId, xpEarned = 100) {
      if (!this.state.completedModules.includes(moduleId)) {
        this.state.completedModules.push(moduleId);
        this.addXP(xpEarned, `Completed Chapter ${moduleId}`);
        
        // Check subject badges
        const mathCount = this.state.completedModules.filter(m => m.includes('math')).length;
        if (mathCount >= 3) this.unlockBadge('math_tamer');

        this.saveState();
      }
    }

    completeLab(labId, xpEarned = 150) {
      if (!this.state.completedLabs.includes(labId)) {
        this.state.completedLabs.push(labId);
        this.addXP(xpEarned, `Completed Interactive Lab`);
        if (labId.includes('3d')) this.unlockBadge('dimension_bender');
        if (labId.includes('atom') || labId.includes('reaction')) this.unlockBadge('quantum_leap');
        if (labId.includes('federalism')) this.unlockBadge('civic_guardian');
        this.saveState();
      }
    }

    unlockBadge(badgeId) {
      if (!this.state.unlockedBadges.includes(badgeId)) {
        this.state.unlockedBadges.push(badgeId);
        this.saveState();
        if (window.GyataAudio) window.GyataAudio.playSuccess();
        window.dispatchEvent(new CustomEvent('gyata:badge-unlocked', {
          detail: { badgeId, badge: this.getBadge(badgeId) }
        }));
      }
    }

    getBadge(badgeId) {
      return BADGE_DEFINITIONS.find(b => b.id === badgeId);
    }

    getAllBadges() {
      return BADGE_DEFINITIONS.map(b => ({
        ...b,
        unlocked: this.state.unlockedBadges.includes(b.id)
      }));
    }

    toggleTheme() {
      const current = this.state.settings.theme;
      const next = current === 'dark' ? 'light' : 'dark';
      this.state.settings.theme = next;
      this.saveState();
      this.applyTheme();
      return next;
    }

    applyTheme() {
      document.documentElement.setAttribute('data-theme', this.state.settings.theme);
    }

    toggleSound() {
      this.state.settings.sound = !this.state.settings.sound;
      this.saveState();
      return this.state.settings.sound;
    }

    setLanguage(lang) {
      if (['en', 'hinglish', 'hi'].includes(lang)) {
        this.state.settings.language = lang;
        this.saveState();
        window.dispatchEvent(new CustomEvent('gyata:language-changed', { detail: { language: lang } }));
      }
    }

    getLanguage() {
      return this.state.settings.language || 'en';
    }

    setLastVisitedLesson(lesson) {
      if (!lesson) return;
      this.state.lastVisitedLesson = {
        id: lesson.id,
        title: lesson.title,
        gradeDisplay: lesson.gradeDisplay,
        gradeId: lesson.gradeId || lesson.grade,
        subject: lesson.subject,
        chapterNumber: lesson.chapterNumber,
        path: lesson.path,
        xp: lesson.xp || 100,
        timestamp: new Date().toISOString()
      };
      this.saveState();
    }

    getLastVisitedLesson() {
      return this.state.lastVisitedLesson || null;
    }

    showXPToast(amount, reason) {
      let toast = document.getElementById('gyata-xp-toast');
      if (!toast) {
        toast = document.createElement('div');
        toast.id = 'gyata-xp-toast';
        toast.className = 'xp-toast';
        document.body.appendChild(toast);
      }

      toast.innerHTML = `
        <span class="xp-toast-amount">+${amount} XP</span>
        <span class="xp-toast-text">${reason || 'Great job!'}</span>
      `;
      toast.classList.add('show');

      clearTimeout(this._toastTimeout);
      this._toastTimeout = setTimeout(() => {
        toast.classList.remove('show');
      }, 3000);
    }

    emitChange() {
      window.dispatchEvent(new CustomEvent('gyata:state-changed', {
        detail: { state: this.state }
      }));
    }

    exportJSON() {
      return JSON.stringify(this.state, null, 2);
    }

    importJSON(jsonString) {
      try {
        const parsed = JSON.parse(jsonString);
        this.state = { ...DEFAULT_STATE, ...parsed };
        this.saveState();
        this.applyTheme();
        return true;
      } catch (e) {
        console.error('Import failed:', e);
        return false;
      }
    }
  }

  window.GyataState = new GyataStateManager();
})();
