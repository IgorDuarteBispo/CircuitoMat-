# Corrigir CSS - PROBLEMA CRÍTICO: Alto contraste com texto branco em fundo branco
# Vou corrigir o alto contraste para garantir legibilidade

css_corrigido = """/* =================================================================
   CIRCUITOMAT - CSS CORRIGIDO COM ALTO CONTRASTE FUNCIONAL
   ================================================================= */

/* Importação de fontes */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

/* Fonte para Dislexia - OpenDyslexic fallback */
@font-face {
    font-family: 'OpenDyslexic';
    src: local('OpenDyslexic'), local('OpenDyslexic-Regular');
    font-weight: normal;
    font-style: normal;
}

/* ===== VARIÁVEIS CSS ===== */
:root {
    /* Cores Principais - Tema Normal */
    --primary: #3B82F6;
    --primary-dark: #1E40AF;
    --secondary: #10B981;
    --accent: #F59E0B;
    --danger: #EF4444;
    --success: #10B981;
    --warning: #F59E0B;
    
    /* Cores de Fundo - Tema Normal */
    --bg-primary: #0F172A;
    --bg-secondary: #1E293B;
    --bg-card: #334155;
    --bg-elevated: #475569;
    --bg-overlay: rgba(15, 23, 42, 0.9);
    
    /* Cores de Texto - Tema Normal */
    --text-primary: #F8FAFC;
    --text-secondary: #CBD5E1;
    --text-muted: #94A3B8;
    --text-inverse: #0F172A;
    
    /* Bordas e Sombras */
    --border-color: #475569;
    --border-radius: 8px;
    --border-radius-lg: 12px;
    --border-radius-xl: 16px;
    --shadow-sm: 0 1px 2px rgba(0, 0, 0, 0.05);
    --shadow-md: 0 4px 6px rgba(0, 0, 0, 0.1);
    --shadow-lg: 0 10px 15px rgba(0, 0, 0, 0.15);
    --shadow-xl: 0 20px 25px rgba(0, 0, 0, 0.25);
    --shadow-glow: 0 0 20px rgba(59, 130, 246, 0.5);
    
    /* Espaçamentos */
    --space-1: 0.25rem;
    --space-2: 0.5rem;
    --space-3: 0.75rem;
    --space-4: 1rem;
    --space-5: 1.25rem;
    --space-6: 1.5rem;
    --space-8: 2rem;
    --space-10: 2.5rem;
    --space-12: 3rem;
    --space-16: 4rem;
    
    /* Fontes */
    --font-primary: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    --font-mono: 'JetBrains Mono', 'Courier New', monospace;
    --font-dyslexic: 'OpenDyslexic', 'Comic Sans MS', cursive;
    
    /* Transições */
    --transition-fast: 150ms ease;
    --transition-normal: 250ms ease;
    --transition-slow: 400ms ease;
    --transition-bounce: 300ms cubic-bezier(0.68, -0.55, 0.265, 1.55);
}

/* ===== CORREÇÃO CRÍTICA: ALTO CONTRASTE FUNCIONAL ===== */
[data-theme="high-contrast"] {
    /* FUNDO PRETO, TEXTO BRANCO - LEGÍVEL! */
    --bg-primary: #000000 !important;
    --bg-secondary: #000000 !important;
    --bg-card: #1a1a1a !important;
    --bg-elevated: #2a2a2a !important;
    --bg-overlay: rgba(0, 0, 0, 0.95) !important;
    
    /* TEXTO BRANCO/AMARELO - VISÍVEL NO FUNDO PRETO! */
    --text-primary: #FFFFFF !important;
    --text-secondary: #FFFF00 !important;
    --text-muted: #CCCCCC !important;
    --text-inverse: #000000 !important;
    
    /* CORES VIBRANTES PARA CONTRASTE */
    --primary: #00FFFF !important;
    --secondary: #00FF00 !important;
    --accent: #FFFF00 !important;
    --success: #00FF00 !important;
    --danger: #FF0000 !important;
    --warning: #FFAA00 !important;
    
    /* BORDAS VISÍVEIS */
    --border-color: #FFFFFF !important;
    --shadow-glow: 0 0 20px #00FFFF !important;
}

/* Garantir que o alto contraste seja aplicado em todos os elementos */
[data-theme="high-contrast"] * {
    border-color: var(--border-color) !important;
}

[data-theme="high-contrast"] body {
    background: var(--bg-primary) !important;
    color: var(--text-primary) !important;
}

[data-theme="high-contrast"] .main-header {
    background: var(--bg-primary) !important;
}

[data-theme="high-contrast"] .nav-btn {
    color: var(--text-primary) !important;
}

[data-theme="high-contrast"] .nav-btn.active {
    color: var(--accent) !important;
    background: var(--bg-card) !important;
}

/* Tema Daltonismo */
[data-theme="colorblind"] {
    --primary: #0173B2;
    --secondary: #029E73;
    --accent: #CC78BC;
    --danger: #DE8F05;
    --warning: #FBAFE4;
}

/* Tamanhos de Fonte */
[data-font-size="small"] { font-size: 14px; }
[data-font-size="medium"] { font-size: 16px; }
[data-font-size="large"] { font-size: 18px; }
[data-font-size="extra-large"] { font-size: 20px; }
[data-font-size="huge"] { font-size: 24px; }

/* Fonte para Dislexia */
[data-dyslexia="true"] * {
    font-family: var(--font-dyslexic) !important;
    letter-spacing: 0.1em !important;
    word-spacing: 0.15em !important;
    line-height: 1.8 !important;
}

/* Animações Pausadas */
[data-animations="paused"] * {
    animation-play-state: paused !important;
    transition: none !important;
}

/* ===== RESET E BASE ===== */
* {
    box-sizing: border-box;
    margin: 0;
    padding: 0;
}

html {
    scroll-behavior: smooth;
    height: 100%;
}

body {
    font-family: var(--font-primary);
    background: linear-gradient(135deg, var(--bg-primary) 0%, var(--bg-secondary) 100%);
    color: var(--text-primary);
    line-height: 1.6;
    min-height: 100vh;
    overflow-x: hidden;
    transition: all var(--transition-normal);
}

/* ===== SKIP LINKS ===== */
.skip-link {
    position: absolute;
    top: -40px;
    left: var(--space-4);
    background: var(--primary);
    color: white;
    padding: var(--space-2) var(--space-4);
    text-decoration: none;
    border-radius: var(--border-radius);
    z-index: 10000;
    font-weight: 500;
    transition: top var(--transition-fast);
}

.skip-link:focus {
    top: var(--space-4);
    outline: 3px solid var(--accent);
    outline-offset: 2px;
}

/* ===== PAINEL DE ACESSIBILIDADE ===== */
.accessibility-panel {
    position: fixed;
    top: var(--space-4);
    right: var(--space-4);
    z-index: 9999;
    background: var(--bg-card);
    border-radius: var(--border-radius-lg);
    box-shadow: var(--shadow-xl);
    backdrop-filter: blur(10px);
    border: 1px solid var(--border-color);
}

.accessibility-toggle {
    display: flex;
    align-items: center;
    gap: var(--space-2);
    background: var(--primary);
    color: white;
    border: none;
    padding: var(--space-3) var(--space-4);
    border-radius: var(--border-radius-lg);
    cursor: pointer;
    font-weight: 600;
    font-size: 0.9rem;
    transition: all var(--transition-normal);
    min-height: 44px;
}

.accessibility-toggle:hover {
    background: var(--primary-dark);
    transform: translateY(-2px);
    box-shadow: var(--shadow-lg);
}

.accessibility-toggle:focus {
    outline: 3px solid var(--accent);
    outline-offset: 2px;
}

.accessibility-toggle .icon {
    font-size: 1.2em;
}

.accessibility-controls {
    position: absolute;
    top: 100%;
    right: 0;
    margin-top: var(--space-2);
    background: var(--bg-elevated);
    border-radius: var(--border-radius-lg);
    padding: var(--space-4);
    min-width: 300px;
    box-shadow: var(--shadow-xl);
    border: 1px solid var(--border-color);
    opacity: 0;
    visibility: hidden;
    transform: translateY(-10px);
    transition: all var(--transition-normal);
}

.accessibility-controls.active {
    opacity: 1;
    visibility: visible;
    transform: translateY(0);
}

.controls-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: var(--space-2);
}

.acc-control {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: var(--space-1);
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    color: var(--text-secondary);
    padding: var(--space-3);
    border-radius: var(--border-radius);
    cursor: pointer;
    transition: all var(--transition-fast);
    min-height: 70px;
    font-size: 0.8rem;
    text-align: center;
}

.acc-control:hover {
    background: var(--primary);
    color: white;
    transform: translateY(-2px);
    box-shadow: var(--shadow-md);
}

.acc-control:focus {
    outline: 2px solid var(--accent);
    outline-offset: 2px;
}

.acc-control.active {
    background: var(--success);
    color: white;
    border-color: var(--success);
}

.acc-control .icon {
    font-size: 1.5em;
}

.acc-control .label {
    font-weight: 500;
    line-height: 1.2;
}

/* ===== LUPA VIRTUAL ===== */
.magnifier {
    position: fixed;
    width: 200px;
    height: 200px;
    border: 3px solid var(--primary);
    border-radius: 50%;
    pointer-events: none;
    z-index: 10000;
    background: white;
    box-shadow: var(--shadow-xl);
    overflow: hidden;
    display: none;
}

.magnifier::before {
    content: '';
    position: absolute;
    top: 50%;
    left: 50%;
    width: 20px;
    height: 2px;
    background: var(--primary);
    transform: translate(-50%, -50%);
}

.magnifier::after {
    content: '';
    position: absolute;
    top: 50%;
    left: 50%;
    width: 2px;
    height: 20px;
    background: var(--primary);
    transform: translate(-50%, -50%);
}

/* ===== GUIA DE FOCO ===== */
.focus-guide {
    position: absolute;
    pointer-events: none;
    z-index: 9998;
    border: 3px solid var(--accent);
    border-radius: var(--border-radius);
    background: rgba(245, 158, 11, 0.1);
    transition: all var(--transition-fast);
    display: none;
}

.focus-guide::before {
    content: '';
    position: absolute;
    top: -3px;
    left: -3px;
    right: -3px;
    bottom: -3px;
    border: 1px solid var(--accent);
    border-radius: var(--border-radius);
    animation: focus-pulse 2s infinite;
}

@keyframes focus-pulse {
    0%, 100% { opacity: 0.3; transform: scale(1); }
    50% { opacity: 0.8; transform: scale(1.02); }
}

/* ===== HEADER PRINCIPAL ===== */
.main-header {
    text-align: center;
    padding: var(--space-16) var(--space-4) var(--space-12);
    position: relative;
    overflow: hidden;
}

.main-header::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: radial-gradient(circle at 50% 50%, rgba(59, 130, 246, 0.1) 0%, transparent 70%);
    animation: header-glow 4s ease-in-out infinite alternate;
}

@keyframes header-glow {
    0% { opacity: 0.3; transform: scale(0.9); }
    100% { opacity: 0.6; transform: scale(1.1); }
}

.header-content {
    position: relative;
    z-index: 1;
}

.animated-title {
    font-size: clamp(2rem, 5vw, 4rem);
    font-weight: 700;
    margin-bottom: var(--space-4);
    display: flex;
    align-items: center;
    justify-content: center;
    gap: var(--space-3);
    animation: title-entrance 1s ease-out;
}

@keyframes title-entrance {
    0% {
        opacity: 0;
        transform: translateY(-30px);
    }
    100% {
        opacity: 1;
        transform: translateY(0);
    }
}

.icon-electric {
    font-size: 1.2em;
    animation: electric-pulse 2s infinite;
}

@keyframes electric-pulse {
    0%, 100% { transform: scale(1); filter: brightness(1); }
    50% { transform: scale(1.1); filter: brightness(1.3) drop-shadow(0 0 10px currentColor); }
}

.text-gradient {
    background: linear-gradient(45deg, var(--primary), var(--secondary), var(--accent));
    -webkit-background-clip: text;
    background-clip: text;
    -webkit-text-fill-color: transparent;
    animation: gradient-shift 3s ease-in-out infinite;
}

@keyframes gradient-shift {
    0%, 100% { filter: hue-rotate(0deg); }
    50% { filter: hue-rotate(60deg); }
}

.sparkle {
    animation: sparkle 1.5s ease-in-out infinite;
}

@keyframes sparkle {
    0%, 100% { opacity: 0.4; transform: scale(0.8) rotate(0deg); }
    50% { opacity: 1; transform: scale(1.2) rotate(180deg); }
}

.subtitle {
    font-size: clamp(1rem, 2.5vw, 1.5rem);
    color: var(--text-secondary);
    margin-bottom: var(--space-8);
    animation: subtitle-fade 1s ease-out 0.3s both;
}

@keyframes subtitle-fade {
    0% { opacity: 0; transform: translateY(20px); }
    100% { opacity: 1; transform: translateY(0); }
}

.feature-badges {
    display: flex;
    justify-content: center;
    gap: var(--space-3);
    flex-wrap: wrap;
    animation: badges-slide 1s ease-out 0.6s both;
}

@keyframes badges-slide {
    0% { opacity: 0; transform: translateY(30px); }
    100% { opacity: 1; transform: translateY(0); }
}

.badge {
    background: var(--bg-card);
    color: var(--text-primary);
    padding: var(--space-2) var(--space-4);
    border-radius: var(--border-radius-lg);
    font-size: 0.9rem;
    font-weight: 500;
    border: 1px solid var(--border-color);
    backdrop-filter: blur(10px);
    transition: all var(--transition-normal);
}

.badge:hover {
    background: var(--primary);
    color: white;
    transform: translateY(-2px);
    box-shadow: var(--shadow-md);
}

/* ===== NAVEGAÇÃO PRINCIPAL ===== */
.main-nav {
    background: var(--bg-card);
    backdrop-filter: blur(10px);
    border-top: 1px solid var(--border-color);
    border-bottom: 1px solid var(--border-color);
    position: sticky;
    top: 0;
    z-index: 100;
}

.nav-list {
    display: flex;
    justify-content: center;
    list-style: none;
    max-width: 1200px;
    margin: 0 auto;
    overflow-x: auto;
    padding: var(--space-2) var(--space-4);
}

.nav-btn {
    background: transparent;
    color: var(--text-secondary);
    border: none;
    padding: var(--space-3) var(--space-6);
    cursor: pointer;
    font-size: 0.95rem;
    font-weight: 500;
    white-space: nowrap;
    border-radius: var(--border-radius);
    transition: all var(--transition-normal);
    position: relative;
    min-height: 44px;
    display: flex;
    align-items: center;
}

.nav-btn::after {
    content: '';
    position: absolute;
    bottom: -var(--space-2);
    left: 50%;
    width: 0;
    height: 3px;
    background: var(--primary);
    border-radius: 2px;
    transition: all var(--transition-normal);
    transform: translateX(-50%);
}

.nav-btn:hover {
    color: var(--text-primary);
    background: rgba(59, 130, 246, 0.1);
}

.nav-btn.active {
    color: var(--primary);
    background: rgba(59, 130, 246, 0.1);
}

.nav-btn.active::after {
    width: 80%;
}

.nav-btn:focus {
    outline: 2px solid var(--accent);
    outline-offset: 2px;
}

/* ===== CONTAINER PRINCIPAL ===== */
.main-container {
    max-width: 1400px;
    margin: 0 auto;
    padding: var(--space-8) var(--space-4);
}

/* ===== PAINÉIS DE CONTEÚDO ===== */
.content-panel {
    display: none;
    animation: panel-enter 0.5s ease-out;
}

.content-panel.active {
    display: block;
}

@keyframes panel-enter {
    0% {
        opacity: 0;
        transform: translateY(20px);
    }
    100% {
        opacity: 1;
        transform: translateY(0);
    }
}

.section-title {
    font-size: clamp(1.5rem, 3vw, 2.5rem);
    font-weight: 700;
    color: var(--primary);
    margin-bottom: var(--space-8);
    text-align: center;
    position: relative;
}

.section-title::after {
    content: '';
    position: absolute;
    bottom: -var(--space-2);
    left: 50%;
    width: 60px;
    height: 3px;
    background: linear-gradient(90deg, var(--primary), var(--secondary));
    border-radius: 2px;
    transform: translateX(-50%);
}

/* ===== SEÇÃO INÍCIO ===== */
.welcome-section {
    text-align: center;
}

.intro-text {
    font-size: 1.2rem;
    color: var(--text-secondary);
    max-width: 800px;
    margin: 0 auto var(--space-12);
    line-height: 1.8;
}

.features-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
    gap: var(--space-8);
    margin-top: var(--space-12);
}

.feature-card {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: var(--border-radius-xl);
    padding: var(--space-8);
    cursor: pointer;
    transition: all var(--transition-normal);
    position: relative;
    overflow: hidden;
    backdrop-filter: blur(10px);
}

.feature-card::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.1), transparent);
    transition: left 0.6s;
}

.feature-card:hover::before {
    left: 100%;
}

.feature-card:hover {
    transform: translateY(-8px);
    box-shadow: var(--shadow-xl);
    border-color: var(--primary);
}

.feature-card:focus {
    outline: 3px solid var(--accent);
    outline-offset: 2px;
}

.card-icon {
    font-size: 4rem;
    margin-bottom: var(--space-6);
    display: block;
    position: relative;
    animation: icon-float 3s ease-in-out infinite;
}

@keyframes icon-float {
    0%, 100% { transform: translateY(0px); }
    50% { transform: translateY(-10px); }
}

.feature-card h3 {
    font-size: 1.5rem;
    font-weight: 600;
    color: var(--primary);
    margin-bottom: var(--space-4);
}

.feature-card p {
    color: var(--text-secondary);
    margin-bottom: var(--space-6);
    font-size: 1.1rem;
    line-height: 1.6;
}

.feature-list {
    list-style: none;
    text-align: left;
}

.feature-list li {
    color: var(--text-secondary);
    margin-bottom: var(--space-2);
    padding-left: var(--space-6);
    position: relative;
    font-size: 0.95rem;
}

.feature-list li::before {
    content: '✓';
    position: absolute;
    left: 0;
    color: var(--success);
    font-weight: bold;
    font-size: 1.1em;
}

.card-glow {
    position: absolute;
    top: 50%;
    left: 50%;
    width: 100px;
    height: 100px;
    background: radial-gradient(circle, var(--primary), transparent);
    opacity: 0;
    transform: translate(-50%, -50%);
    transition: opacity var(--transition-slow);
    pointer-events: none;
}

.feature-card:hover .card-glow {
    opacity: 0.1;
}

/* ===== SEÇÃO SIMULADOR ===== */
.simulator-container {
    max-width: 1200px;
    margin: 0 auto;
}

.simulator-layout {
    display: grid;
    grid-template-columns: 1fr 2fr;
    gap: var(--space-8);
    align-items: start;
}

.controls-section {
    background: var(--bg-card);
    border-radius: var(--border-radius-lg);
    padding: var(--space-6);
    border: 1px solid var(--border-color);
    position: sticky;
    top: var(--space-8);
}

.controls-section h3 {
    font-size: 1.3rem;
    color: var(--primary);
    margin-bottom: var(--space-6);
    font-weight: 600;
}

.circuit-type-selector {
    border: 1px solid var(--border-color);
    border-radius: var(--border-radius);
    padding: var(--space-4);
    margin-bottom: var(--space-6);
}

.circuit-type-selector legend {
    font-weight: 600;
    color: var(--text-primary);
    padding: 0 var(--space-2);
}

.radio-group {
    display: flex;
    flex-direction: column;
    gap: var(--space-3);
}

.radio-option {
    display: flex;
    align-items: flex-start;
    gap: var(--space-3);
    cursor: pointer;
    padding: var(--space-3);
    border-radius: var(--border-radius);
    transition: background-color var(--transition-fast);
    min-height: 44px;
}

.radio-option:hover {
    background: rgba(59, 130, 246, 0.1);
}

.radio-option input[type="radio"] {
    display: none;
}

.radio-indicator {
    width: 20px;
    height: 20px;
    border: 2px solid var(--border-color);
    border-radius: 50%;
    position: relative;
    transition: border-color var(--transition-fast);
    flex-shrink: 0;
    margin-top: 2px;
}

.radio-option input[type="radio"]:checked + .radio-indicator {
    border-color: var(--primary);
}

.radio-option input[type="radio"]:checked + .radio-indicator::after {
    content: '';
    position: absolute;
    top: 50%;
    left: 50%;
    width: 10px;
    height: 10px;
    background: var(--primary);
    border-radius: 50%;
    transform: translate(-50%, -50%);
    animation: radio-pop 0.2s ease-out;
}

@keyframes radio-pop {
    0% { transform: translate(-50%, -50%) scale(0); }
    100% { transform: translate(-50%, -50%) scale(1); }
}

.radio-label {
    font-weight: 600;
    color: var(--text-primary);
    line-height: 1.3;
}

.radio-description {
    font-size: 0.9rem;
    color: var(--text-muted);
    line-height: 1.4;
}

.parameter-controls {
    margin-bottom: var(--space-6);
}

.control-group {
    margin-bottom: var(--space-6);
}

.control-label {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: var(--space-3);
    font-weight: 500;
    color: var(--text-primary);
}

.value-display {
    background: var(--bg-elevated);
    color: var(--accent);
    padding: var(--space-1) var(--space-3);
    border-radius: var(--border-radius);
    font-family: var(--font-mono);
    font-weight: 600;
    font-size: 0.9rem;
    border: 1px solid var(--border-color);
}

.slider {
    width: 100%;
    height: 8px;
    background: var(--bg-elevated);
    border-radius: 4px;
    outline: none;
    cursor: pointer;
    -webkit-appearance: none;
    margin-bottom: var(--space-2);
    border: 1px solid var(--border-color);
}

.slider::-webkit-slider-thumb {
    -webkit-appearance: none;
    width: 24px;
    height: 24px;
    background: var(--primary);
    border-radius: 50%;
    cursor: pointer;
    box-shadow: var(--shadow-md);
    border: 2px solid white;
    transition: all var(--transition-fast);
}

.slider::-webkit-slider-thumb:hover {
    transform: scale(1.1);
    box-shadow: var(--shadow-lg);
}

.slider::-moz-range-thumb {
    width: 24px;
    height: 24px;
    background: var(--primary);
    border-radius: 50%;
    cursor: pointer;
    border: 2px solid white;
    box-shadow: var(--shadow-md);
    transition: all var(--transition-fast);
}

.slider:focus {
    outline: 2px solid var(--accent);
    outline-offset: 2px;
}

.control-description {
    font-size: 0.85rem;
    color: var(--text-muted);
    line-height: 1.4;
    margin-top: var(--space-1);
}

.action-controls {
    display: flex;
    flex-direction: column;
    gap: var(--space-3);
}

.primary-button,
.secondary-button {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: var(--space-2);
    padding: var(--space-4);
    border: none;
    border-radius: var(--border-radius);
    cursor: pointer;
    font-size: 1rem;
    font-weight: 600;
    transition: all var(--transition-normal);
    min-height: 44px;
    position: relative;
    overflow: hidden;
}

.primary-button {
    background: var(--primary);
    color: white;
}

.primary-button::before {
    content: '';
    position: absolute;
    top: 50%;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
    transform: translateY(-50%);
    transition: left 0.5s;
}

.primary-button:hover::before {
    left: 100%;
}

.primary-button:hover {
    background: var(--primary-dark);
    transform: translateY(-2px);
    box-shadow: var(--shadow-lg);
}

.secondary-button {
    background: var(--bg-elevated);
    color: var(--text-primary);
    border: 1px solid var(--border-color);
}

.secondary-button:hover {
    background: var(--bg-card);
    transform: translateY(-2px);
    box-shadow: var(--shadow-md);
}

.btn-icon {
    font-size: 1.2em;
}

/* ===== VISUALIZAÇÃO ===== */
.visualization-section {
    display: flex;
    flex-direction: column;
    gap: var(--space-6);
}

.canvas-container {
    position: relative;
    background: white;
    border-radius: var(--border-radius-lg);
    padding: var(--space-4);
    border: 2px solid var(--border-color);
    box-shadow: var(--shadow-lg);
}

#circuit-canvas {
    width: 100%;
    max-width: 600px;
    height: 400px;
    border-radius: var(--border-radius);
    display: block;
    margin: 0 auto;
}

.canvas-description {
    margin-top: var(--space-3);
    padding: var(--space-3);
    background: var(--bg-card);
    border-radius: var(--border-radius);
    font-size: 0.9rem;
    color: var(--text-secondary);
    border: 1px solid var(--border-color);
}

.results-container {
    background: var(--bg-card);
    border-radius: var(--border-radius-lg);
    padding: var(--space-6);
    border: 1px solid var(--border-color);
}

.results-container h4 {
    color: var(--primary);
    margin-bottom: var(--space-4);
    font-size: 1.2rem;
    font-weight: 600;
}

.results-display {
    background: var(--bg-elevated);
    padding: var(--space-4);
    border-radius: var(--border-radius);
    margin-bottom: var(--space-6);
    font-family: var(--font-mono);
    font-size: 0.95rem;
    line-height: 1.6;
    border: 1px solid var(--border-color);
}

.math-explanation h4 {
    color: var(--secondary);
    margin-bottom: var(--space-3);
    font-size: 1.1rem;
}

.math-steps {
    background: var(--bg-elevated);
    padding: var(--space-4);
    border-radius: var(--border-radius);
    font-family: var(--font-mono);
    font-size: 0.9rem;
    line-height: 1.8;
    border: 1px solid var(--border-color);
}

/* ===== SEÇÃO TEORIA ===== */
.theory-container {
    max-width: 1000px;
    margin: 0 auto;
}

.theory-content {
    background: var(--bg-card);
    border-radius: var(--border-radius-lg);
    padding: var(--space-8);
    border: 1px solid var(--border-color);
}

.theory-main-panel h3 {
    font-size: 1.8rem;
    color: var(--primary);
    margin-bottom: var(--space-6);
    font-weight: 700;
}

.concept-card {
    background: var(--bg-elevated);
    padding: var(--space-6);
    border-radius: var(--border-radius-lg);
    margin-bottom: var(--space-8);
    border: 1px solid var(--border-color);
    border-left: 4px solid var(--accent);
}

.concept-description {
    font-size: 1.1rem;
    line-height: 1.8;
    margin-bottom: var(--space-6);
    color: var(--text-primary);
}

.formula-display {
    background: var(--bg-primary);
    color: var(--accent);
    padding: var(--space-6);
    border-radius: var(--border-radius);
    font-family: var(--font-mono);
    font-size: 2rem;
    text-align: center;
    margin: var(--space-6) 0;
    border: 2px solid var(--accent);
    font-weight: bold;
    position: relative;
    overflow: hidden;
}

.formula-display::before {
    content: '';
    position: absolute;
    top: 0;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(245, 158, 11, 0.2), transparent);
    animation: formula-shine 3s infinite;
}

@keyframes formula-shine {
    0% { left: -100%; }
    100% { left: 100%; }
}

.definition-list {
    display: grid;
    gap: var(--space-4);
    margin-top: var(--space-4);
}

.definition-list dt {
    font-weight: 700;
    color: var(--primary);
    font-size: 1.1rem;
}

.definition-list dd {
    color: var(--text-secondary);
    margin-left: var(--space-4);
    line-height: 1.6;
}

.interactive-demo {
    background: var(--bg-primary);
    padding: var(--space-6);
    border-radius: var(--border-radius-lg);
    margin-top: var(--space-8);
    border: 1px solid var(--border-color);
}

.interactive-demo h4 {
    color: var(--secondary);
    margin-bottom: var(--space-4);
    font-size: 1.3rem;
    font-weight: 600;
}

.demo-controls {
    display: flex;
    flex-direction: column;
    gap: var(--space-6);
    margin-top: var(--space-4);
}

.demo-control {
    display: flex;
    flex-direction: column;
    gap: var(--space-2);
}

.demo-control label {
    display: flex;
    justify-content: space-between;
    align-items: center;
    color: var(--text-primary);
    font-weight: 500;
}

.demo-slider {
    width: 100%;
    height: 6px;
    background: var(--bg-elevated);
    border-radius: 3px;
    outline: none;
    cursor: pointer;
    -webkit-appearance: none;
    border: 1px solid var(--border-color);
}

.demo-slider::-webkit-slider-thumb {
    -webkit-appearance: none;
    width: 20px;
    height: 20px;
    background: var(--secondary);
    border-radius: 50%;
    cursor: pointer;
    box-shadow: var(--shadow-md);
    transition: all var(--transition-fast);
}

.demo-slider::-webkit-slider-thumb:hover {
    transform: scale(1.1);
    box-shadow: var(--shadow-lg);
}

.demo-result {
    background: var(--accent);
    color: var(--text-inverse);
    padding: var(--space-4);
    border-radius: var(--border-radius);
    font-weight: bold;
    text-align: center;
    font-size: 1.2rem;
    font-family: var(--font-mono);
    animation: result-pulse 1s ease-in-out infinite alternate;
}

@keyframes result-pulse {
    0% { transform: scale(1); }
    100% { transform: scale(1.02); }
}

/* Fórmulas em grid */
.formulas-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
    gap: var(--space-4);
    margin-top: var(--space-4);
}

.formula-item {
    background: var(--bg-primary);
    padding: var(--space-4);
    border-radius: var(--border-radius);
    text-align: center;
    border: 1px solid var(--border-color);
}

.formula-small {
    font-family: var(--font-mono);
    font-size: 1.2rem;
    color: var(--accent);
    font-weight: bold;
    margin-bottom: var(--space-2);
}

.examples-list {
    margin-top: var(--space-4);
}

.example-item {
    background: var(--bg-primary);
    padding: var(--space-3);
    border-radius: var(--border-radius);
    margin-bottom: var(--space-3);
    border-left: 3px solid var(--secondary);
}

/* ===== SEÇÃO CALCULADORA ===== */
.calculator-container {
    max-width: 800px;
    margin: 0 auto;
}

.calc-content {
    background: var(--bg-card);
    border-radius: var(--border-radius-lg);
    padding: var(--space-8);
    border: 1px solid var(--border-color);
}

.calc-main-panel h3 {
    font-size: 1.5rem;
    color: var(--secondary);
    margin-bottom: var(--space-6);
    font-weight: 600;
}

.calc-instructions {
    background: var(--bg-elevated);
    padding: var(--space-4);
    border-radius: var(--border-radius);
    margin-bottom: var(--space-6);
    color: var(--text-primary);
    border: 1px solid var(--border-color);
    border-left: 4px solid var(--accent);
}

.calc-form {
    display: flex;
    flex-direction: column;
    gap: var(--space-4);
    margin-bottom: var(--space-6);
}

.input-row {
    display: flex;
    flex-direction: column;
    gap: var(--space-2);
}

.input-row label {
    color: var(--text-primary);
    font-weight: 500;
    font-size: 1rem;
}

.input-row input {
    background: var(--bg-elevated);
    border: 1px solid var(--border-color);
    color: var(--text-primary);
    padding: var(--space-3);
    border-radius: var(--border-radius);
    font-size: 1rem;
    transition: all var(--transition-fast);
    min-height: 44px;
}

.input-row input:focus {
    outline: 2px solid var(--accent);
    outline-offset: 2px;
    border-color: var(--accent);
    box-shadow: var(--shadow-glow);
}

.input-row input::placeholder {
    color: var(--text-muted);
}

.calculate-btn {
    background: var(--secondary);
    color: white;
    border: none;
    padding: var(--space-4);
    border-radius: var(--border-radius);
    cursor: pointer;
    font-size: 1.1rem;
    font-weight: 600;
    transition: all var(--transition-normal);
    min-height: 44px;
    position: relative;
    overflow: hidden;
}

.calculate-btn::before {
    content: '';
    position: absolute;
    top: 50%;
    left: -100%;
    width: 100%;
    height: 100%;
    background: linear-gradient(90deg, transparent, rgba(255,255,255,0.3), transparent);
    transform: translateY(-50%);
    transition: left 0.5s;
}

.calculate-btn:hover::before {
    left: 100%;
}

.calculate-btn:hover {
    background: #059669;
    transform: translateY(-2px);
    box-shadow: var(--shadow-lg);
}

.calc-result {
    background: var(--bg-elevated);
    padding: var(--space-4);
    border-radius: var(--border-radius);
    font-family: var(--font-mono);
    font-size: 0.95rem;
    line-height: 1.8;
    min-height: 60px;
    border: 1px solid var(--border-color);
}

/* ===== SEÇÃO EXERCÍCIOS ===== */
.exercises-container {
    max-width: 1000px;
    margin: 0 auto;
}

.exercises-intro {
    text-align: center;
    color: var(--text-secondary);
    margin-bottom: var(--space-8);
    font-size: 1.2rem;
    line-height: 1.6;
}

.exercise-item {
    background: var(--bg-card);
    border-radius: var(--border-radius-lg);
    padding: var(--space-6);
    margin-bottom: var(--space-8);
    border: 1px solid var(--border-color);
    position: relative;
    transition: all var(--transition-normal);
}

.exercise-item:hover {
    transform: translateY(-4px);
    box-shadow: var(--shadow-lg);
    border-color: var(--primary);
}

.exercise-item h3 {
    color: var(--accent);
    margin-bottom: var(--space-4);
    font-size: 1.4rem;
    font-weight: 600;
}

.problem-statement {
    margin-bottom: var(--space-6);
}

.problem-statement p {
    color: var(--text-primary);
    line-height: 1.8;
    margin-bottom: var(--space-4);
    font-size: 1.1rem;
}

.problem-data {
    background: var(--bg-elevated);
    padding: var(--space-4);
    border-radius: var(--border-radius);
    border-left: 4px solid var(--secondary);
    border: 1px solid var(--border-color);
}

.problem-data strong {
    color: var(--secondary);
    font-weight: 600;
}

.problem-data ul {
    margin-top: var(--space-2);
    padding-left: var(--space-6);
}

.problem-data li {
    color: var(--text-secondary);
    margin-bottom: var(--space-1);
    line-height: 1.5;
}

.solution-area {
    display: flex;
    align-items: center;
    gap: var(--space-3);
    flex-wrap: wrap;
}

.solution-area label {
    color: var(--text-primary);
    font-weight: 500;
    font-size: 1rem;
}

.solution-area input {
    background: var(--bg-elevated);
    border: 1px solid var(--border-color);
    color: var(--text-primary);
    padding: var(--space-3);
    border-radius: var(--border-radius);
    font-size: 1rem;
    width: 120px;
    min-height: 44px;
    transition: all var(--transition-fast);
}

.solution-area input:focus {
    outline: 2px solid var(--accent);
    outline-offset: 2px;
    border-color: var(--accent);
}

.check-btn {
    background: var(--success);
    color: white;
    border: none;
    padding: var(--space-3) var(--space-4);
    border-radius: var(--border-radius);
    cursor: pointer;
    font-weight: 600;
    transition: all var(--transition-normal);
    min-height: 44px;
}

.check-btn:hover {
    background: #059669;
    transform: translateY(-2px);
    box-shadow: var(--shadow-md);
}

.feedback {
    margin-top: var(--space-3);
    padding: var(--space-3);
    border-radius: var(--border-radius);
    font-weight: 600;
    width: 100%;
    transition: all var(--transition-normal);
}

.feedback.correct {
    background: var(--success);
    color: white;
    border: 1px solid var(--success);
    animation: feedback-success 0.5s ease-out;
}

.feedback.incorrect {
    background: var(--danger);
    color: white;
    border: 1px solid var(--danger);
    animation: feedback-error 0.5s ease-out;
}

@keyframes feedback-success {
    0% { opacity: 0; transform: translateY(10px); }
    100% { opacity: 1; transform: translateY(0); }
}

@keyframes feedback-error {
    0% { opacity: 0; transform: translateX(-10px); }
    25% { transform: translateX(10px); }
    75% { transform: translateX(-5px); }
    100% { opacity: 1; transform: translateX(0); }
}

/* ===== SEÇÃO AJUDA ===== */
.help-container {
    max-width: 800px;
    margin: 0 auto;
}

.help-topics {
    display: flex;
    flex-direction: column;
    gap: var(--space-4);
}

.help-topic {
    background: var(--bg-card);
    border: 1px solid var(--border-color);
    border-radius: var(--border-radius-lg);
    overflow: hidden;
    transition: all var(--transition-normal);
}

.help-topic:hover {
    border-color: var(--primary);
    box-shadow: var(--shadow-md);
}

.help-topic summary {
    padding: var(--space-6);
    cursor: pointer;
    font-size: 1.1rem;
    font-weight: 600;
    color: var(--accent);
    background: var(--bg-elevated);
    transition: all var(--transition-fast);
    min-height: 44px;
    display: flex;
    align-items: center;
    position: relative;
}

.help-topic summary:hover {
    background: rgba(245, 158, 11, 0.1);
}

.help-topic summary::marker {
    display: none;
}

.help-topic summary::after {
    content: '▼';
    position: absolute;
    right: var(--space-6);
    transition: transform var(--transition-fast);
    font-size: 0.8em;
}

.help-topic[open] summary::after {
    transform: rotate(180deg);
}

.help-topic[open] summary {
    border-bottom: 1px solid var(--border-color);
}

.help-content {
    padding: var(--space-6);
    line-height: 1.8;
    animation: help-expand 0.3s ease-out;
}

@keyframes help-expand {
    0% {
        opacity: 0;
        transform: translateY(-10px);
    }
    100% {
        opacity: 1;
        transform: translateY(0);
    }
}

.help-content ul,
.help-content ol {
    padding-left: var(--space-6);
    margin: var(--space-4) 0;
}

.help-content li {
    color: var(--text-secondary);
    margin-bottom: var(--space-2);
    line-height: 1.6;
}

.help-content strong {
    color: var(--text-primary);
    font-weight: 600;
}

kbd {
    background: var(--bg-elevated);
    color: var(--accent);
    padding: var(--space-1) var(--space-2);
    border-radius: 4px;
    font-family: var(--font-mono);
    font-size: 0.85rem;
    border: 1px solid var(--border-color);
    font-weight: 600;
}

/* ===== UTILITÁRIOS ===== */
.sr-only {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip: rect(0, 0, 0, 0);
    white-space: nowrap;
    border: 0;
}

/* Melhor foco visível */
:focus-visible {
    outline: 2px solid var(--accent) !important;
    outline-offset: 2px !important;
    border-radius: var(--border-radius) !important;
}

/* Loading indicator */
.loading {
    display: inline-block;
    width: 20px;
    height: 20px;
    border: 3px solid rgba(59, 130, 246, 0.3);
    border-radius: 50%;
    border-top-color: var(--primary);
    animation: loading-spin 1s ease-in-out infinite;
}

@keyframes loading-spin {
    to { transform: rotate(360deg); }
}

/* ===== RESPONSIVIDADE ===== */
@media (max-width: 768px) {
    .simulator-layout {
        grid-template-columns: 1fr;
        gap: var(--space-6);
    }
    
    .controls-section {
        position: static;
    }
    
    .features-grid {
        grid-template-columns: 1fr;
        gap: var(--space-6);
    }
    
    .nav-list {
        justify-content: flex-start;
        padding: var(--space-2);
    }
    
    .nav-btn {
        padding: var(--space-2) var(--space-4);
        font-size: 0.9rem;
    }
    
    .animated-title {
        font-size: 2rem;
        flex-direction: column;
        gap: var(--space-2);
    }
    
    .feature-badges {
        flex-direction: column;
        align-items: center;
        gap: var(--space-2);
    }
    
    .solution-area {
        flex-direction: column;
        align-items: stretch;
        gap: var(--space-4);
    }
    
    .solution-area input {
        width: 100%;
    }
    
    .controls-grid {
        grid-template-columns: 1fr;
    }
    
    .accessibility-controls {
        min-width: 280px;
        right: -20px;
    }
    
    .formulas-grid {
        grid-template-columns: 1fr;
    }
}

@media (max-width: 480px) {
    .main-container {
        padding: var(--space-6) var(--space-3);
    }
    
    .accessibility-panel {
        top: var(--space-2);
        right: var(--space-2);
    }
    
    .accessibility-toggle .text {
        display: none;
    }
    
    #circuit-canvas {
        height: 300px;
    }
    
    .demo-controls {
        gap: var(--space-8);
    }
    
    .animated-title {
        font-size: 1.8rem;
    }
    
    .section-title {
        font-size: 1.8rem;
    }
}

/* ===== PREFERÊNCIAS DE MOVIMENTO REDUZIDO ===== */
@media (prefers-reduced-motion: reduce) {
    * {
        animation-duration: 0.01ms !important;
        animation-iteration-count: 1 !important;
        transition-duration: 0.01ms !important;
        scroll-behavior: auto !important;
    }
    
    .focus-guide::before {
        animation: none;
    }
}

/* ===== MODO ESCURO FORÇADO ===== */
@media (prefers-color-scheme: dark) {
    :root {
        color-scheme: dark;
    }
}

/* ===== IMPRESSÃO ===== */
@media print {
    .accessibility-panel,
    .main-nav,
    .action-controls,
    .magnifier,
    .focus-guide {
        display: none !important;
    }
    
    body {
        background: white !important;
        color: black !important;
    }
    
    .content-panel {
        display: block !important;
        page-break-after: always;
    }
    
    .feature-card,
    .exercise-item {
        break-inside: avoid;
    }
}"""

with open("style.css", "w", encoding="utf-8") as f:
    f.write(css_corrigido)

print("✅ CSS corrigido - ALTO CONTRASTE FUNCIONAL!")
print("🎨 Correção aplicada:")
print("   • Fundo: PRETO (#000000)")
print("   • Texto: BRANCO (#FFFFFF)")  
print("   • Destaque: AMARELO (#FFFF00)")
print("   • Links/Botões: CYAN (#00FFFF)")
print("   • Sucesso: VERDE (#00FF00)")
print("   • Erro: VERMELHO (#FF0000)")
print("   • Aplicação: !important para garantir sobreposição")