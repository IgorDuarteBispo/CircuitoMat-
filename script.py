# Corrigir os problemas reportados: calculadora, teoria e alto contraste
# Vou criar uma versão corrigida com todas as funcionalidades funcionando

html_corrigido = """<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>CircuitoMat - Laboratório Virtual Acessível</title>
    <link rel="stylesheet" href="style.css">
    <meta name="description" content="Simulador inclusivo de circuitos elétricos com recursos de acessibilidade avançados">
    
    <!-- Meta tags para tecnologia assistiva -->
    <meta name="theme-color" content="#FF6B6B">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
</head>
<body data-font-size="medium">
    <!-- Skip Links para Navegação -->
    <a href="#main-content" class="skip-link">Pular para conteúdo principal</a>
    <a href="#accessibility-panel" class="skip-link">Ir para opções de acessibilidade</a>

    <!-- Painel de Acessibilidade Fixo -->
    <div id="accessibility-panel" class="accessibility-panel" role="toolbar" aria-label="Ferramentas de Acessibilidade">
        <button id="accessibility-toggle" class="accessibility-toggle" aria-expanded="false" aria-label="Abrir painel de acessibilidade">
            <span class="icon">♿</span>
            <span class="text">Acessibilidade</span>
        </button>
        
        <div id="accessibility-controls" class="accessibility-controls" aria-hidden="true">
            <div class="controls-grid">
                <button id="contrast-btn" class="acc-control" aria-pressed="false" title="Alternar alto contraste">
                    <span class="icon">🎨</span>
                    <span class="label">Alto Contraste</span>
                </button>
                
                <button id="font-increase-btn" class="acc-control" title="Aumentar tamanho da fonte">
                    <span class="icon">🔍+</span>
                    <span class="label">Fonte Maior</span>
                </button>
                
                <button id="font-decrease-btn" class="acc-control" title="Diminuir tamanho da fonte">
                    <span class="icon">🔍-</span>
                    <span class="label">Fonte Menor</span>
                </button>
                
                <button id="dyslexia-btn" class="acc-control" aria-pressed="false" title="Ativar fonte para dislexia">
                    <span class="icon">📖</span>
                    <span class="label">Dislexia</span>
                </button>
                
                <button id="colorblind-btn" class="acc-control" aria-pressed="false" title="Modo para daltonismo">
                    <span class="icon">🌈</span>
                    <span class="label">Daltonismo</span>
                </button>
                
                <button id="magnifier-btn" class="acc-control" aria-pressed="false" title="Ativar lupa virtual">
                    <span class="icon">🔍</span>
                    <span class="label">Lupa</span>
                </button>
                
                <button id="focus-guide-btn" class="acc-control" aria-pressed="false" title="Ativar guia de foco">
                    <span class="icon">🎯</span>
                    <span class="label">Guia de Foco</span>
                </button>
                
                <button id="text-reader-btn" class="acc-control" aria-pressed="false" title="Ativar leitor de texto">
                    <span class="icon">🔊</span>
                    <span class="label">Leitor</span>
                </button>
                
                <button id="animation-toggle-btn" class="acc-control" aria-pressed="false" title="Pausar animações">
                    <span class="icon">⏸️</span>
                    <span class="label">Pausar Animações</span>
                </button>
            </div>
        </div>
    </div>

    <!-- Lupa Virtual -->
    <div id="magnifier" class="magnifier" aria-hidden="true"></div>

    <!-- Guia de Foco -->
    <div id="focus-guide" class="focus-guide" aria-hidden="true"></div>

    <!-- Header Principal -->
    <header class="main-header" role="banner">
        <div class="header-content">
            <h1 class="animated-title">
                <span class="icon-electric">⚡</span>
                <span class="text-gradient">CircuitoMat</span>
                <span class="sparkle">✨</span>
            </h1>
            <p class="subtitle">Laboratório Virtual de Eletricidade e Matemática</p>
            <div class="feature-badges">
                <span class="badge">♿ 100% Acessível</span>
                <span class="badge">🎓 Ensino Fundamental e Médio</span>
                <span class="badge">🔊 Com Leitor de Texto</span>
                <span class="badge">📱 Multi-Plataforma</span>
            </div>
        </div>
    </header>

    <!-- Navegação Principal -->
    <nav class="main-nav" role="navigation" aria-label="Menu principal">
        <ul class="nav-list">
            <li><button id="home-tab" class="nav-btn active" role="tab" aria-selected="true" aria-controls="home-panel">🏠 Início</button></li>
            <li><button id="simulator-tab" class="nav-btn" role="tab" aria-selected="false" aria-controls="simulator-panel">🔌 Simulador</button></li>
            <li><button id="theory-tab" class="nav-btn" role="tab" aria-selected="false" aria-controls="theory-panel">📚 Teoria</button></li>
            <li><button id="calculator-tab" class="nav-btn" role="tab" aria-selected="false" aria-controls="calculator-panel">🧮 Calculadora</button></li>
            <li><button id="exercises-tab" class="nav-btn" role="tab" aria-selected="false" aria-controls="exercises-panel">📝 Exercícios</button></li>
            <li><button id="help-tab" class="nav-btn" role="tab" aria-selected="false" aria-controls="help-panel">❓ Ajuda</button></li>
        </ul>
    </nav>

    <!-- Container Principal -->
    <main id="main-content" class="main-container" role="main">
        
        <!-- Painel Início -->
        <section id="home-panel" class="content-panel active" role="tabpanel" aria-labelledby="home-tab">
            <div class="welcome-section">
                <h2 class="section-title">Bem-vindo ao CircuitoMat!</h2>
                <p class="intro-text">
                    Explore a fascinante conexão entre <strong>eletricidade</strong> e <strong>matemática</strong> 
                    através de simulações visuais interativas, projetadas com recursos de acessibilidade avançados.
                </p>
                
                <div class="features-grid">
                    <div class="feature-card" tabindex="0" role="button" data-target="simulator" data-text="Simulador de Circuitos Elétricos. Monte circuitos série, paralelo e mistos com visualização em tempo real. Aplica a Lei de Ohm e calcula automaticamente corrente, tensão e resistência.">
                        <div class="card-icon">🔌</div>
                        <h3>Simulador de Circuitos</h3>
                        <p>Monte circuitos série, paralelo e mistos com componentes virtuais</p>
                        <ul class="feature-list">
                            <li>✓ Lei de Ohm aplicada</li>
                            <li>✓ Cálculos automáticos</li>
                            <li>✓ Animações visuais</li>
                        </ul>
                        <div class="card-glow"></div>
                    </div>
                    
                    <div class="feature-card" tabindex="0" role="button" data-target="theory" data-text="Teoria da Lei de Ohm. Conceitos fundamentais de eletricidade explicados de forma visual com demonstração interativa e fórmulas matemáticas.">
                        <div class="card-icon">📚</div>
                        <h3>Lei de Ohm</h3>
                        <p>Conceitos fundamentais explicados visualmente</p>
                        <ul class="feature-list">
                            <li>✓ Fórmula V = I × R</li>
                            <li>✓ Demonstração interativa</li>
                            <li>✓ Relações matemáticas</li>
                        </ul>
                        <div class="card-glow"></div>
                    </div>
                    
                    <div class="feature-card" tabindex="0" role="button" data-target="calculator" data-text="Calculadora da Lei de Ohm. Ferramenta para calcular tensão, corrente ou resistência conhecendo dois dos três valores.">
                        <div class="card-icon">🧮</div>
                        <h3>Calculadora Lei de Ohm</h3>
                        <p>Calcule V, I ou R automaticamente</p>
                        <ul class="feature-list">
                            <li>✓ Tensão (V = I × R)</li>
                            <li>✓ Corrente (I = V / R)</li>
                            <li>✓ Resistência (R = V / I)</li>
                        </ul>
                        <div class="card-glow"></div>
                    </div>
                    
                    <div class="feature-card" tabindex="0" role="button" data-target="exercises" data-text="Exercícios Práticos do Cotidiano. Problemas contextualizados incluindo conta de luz residencial e cálculos de circuitos com lâmpadas.">
                        <div class="card-icon">📝</div>
                        <h3>Exercícios Práticos</h3>
                        <p>Problemas contextualizados do cotidiano</p>
                        <ul class="feature-list">
                            <li>✓ Conta de luz</li>
                            <li>✓ Circuitos residenciais</li>
                            <li>✓ Verificação automática</li>
                        </ul>
                        <div class="card-glow"></div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Painel Simulador -->
        <section id="simulator-panel" class="content-panel" role="tabpanel" aria-labelledby="simulator-tab">
            <div class="simulator-container">
                <h2 class="section-title">🔌 Simulador de Circuitos Elétricos</h2>
                
                <div class="simulator-layout">
                    <aside class="controls-section" aria-label="Controles do simulador">
                        <h3>Configurações do Circuito</h3>
                        
                        <fieldset class="circuit-type-selector">
                            <legend>Tipo de Circuito:</legend>
                            <div class="radio-group">
                                <label class="radio-option">
                                    <input type="radio" name="circuit-type" value="series" checked>
                                    <span class="radio-indicator"></span>
                                    <span class="radio-label">Série</span>
                                    <span class="radio-description">Componentes em sequência</span>
                                </label>
                                <label class="radio-option">
                                    <input type="radio" name="circuit-type" value="parallel">
                                    <span class="radio-indicator"></span>
                                    <span class="radio-label">Paralelo</span>
                                    <span class="radio-description">Componentes em ramos</span>
                                </label>
                            </div>
                        </fieldset>
                        
                        <div class="parameter-controls">
                            <div class="control-group">
                                <label for="voltage-slider" class="control-label">
                                    Tensão da Fonte: <span id="voltage-value" class="value-display">12V</span>
                                </label>
                                <input type="range" id="voltage-slider" class="slider" 
                                       min="3" max="24" step="0.5" value="12"
                                       aria-describedby="voltage-description">
                                <div id="voltage-description" class="control-description">
                                    Tensão fornecida pela bateria ou fonte de energia
                                </div>
                            </div>
                            
                            <div class="control-group">
                                <label for="resistance1-slider" class="control-label">
                                    Resistor 1: <span id="resistance1-value" class="value-display">100Ω</span>
                                </label>
                                <input type="range" id="resistance1-slider" class="slider"
                                       min="10" max="1000" step="5" value="100"
                                       aria-describedby="resistance1-description">
                                <div id="resistance1-description" class="control-description">
                                    Primeiro resistor do circuito
                                </div>
                            </div>
                            
                            <div class="control-group">
                                <label for="resistance2-slider" class="control-label">
                                    Resistor 2: <span id="resistance2-value" class="value-display">200Ω</span>
                                </label>
                                <input type="range" id="resistance2-slider" class="slider"
                                       min="10" max="1000" step="5" value="200"
                                       aria-describedby="resistance2-description">
                                <div id="resistance2-description" class="control-description">
                                    Segundo resistor do circuito
                                </div>
                            </div>
                        </div>
                        
                        <div class="action-controls">
                            <button id="run-simulation" class="primary-button" data-text="Executar simulação do circuito elétrico">
                                <span class="btn-icon">▶️</span>
                                <span class="btn-text">Executar Simulação</span>
                            </button>
                            <button id="reset-simulation" class="secondary-button" data-text="Reiniciar simulação">
                                <span class="btn-icon">🔄</span>
                                <span class="btn-text">Reiniciar</span>
                            </button>
                        </div>
                    </aside>
                    
                    <div class="visualization-section">
                        <div class="canvas-container">
                            <canvas id="circuit-canvas" width="600" height="400" 
                                    aria-label="Visualização do circuito elétrico">
                                Seu navegador não suporta canvas. Use um navegador mais recente.
                            </canvas>
                            <div id="canvas-description" class="canvas-description" aria-live="polite">
                                Canvas mostrando circuito elétrico. Configure os parâmetros e execute a simulação.
                            </div>
                        </div>
                        
                        <div class="results-container">
                            <h4>📊 Resultados dos Cálculos</h4>
                            <div id="calculation-results" class="results-display" aria-live="polite">
                                <p>Configure os parâmetros e execute a simulação para ver os resultados.</p>
                            </div>
                            
                            <div class="math-explanation">
                                <h4>🔢 Passos Matemáticos</h4>
                                <div id="math-steps" class="math-steps" aria-live="polite">
                                    <p>Os cálculos matemáticos aparecerão aqui passo a passo.</p>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Painel Teoria -->
        <section id="theory-panel" class="content-panel" role="tabpanel" aria-labelledby="theory-tab">
            <div class="theory-container">
                <h2 class="section-title">📚 Lei de Ohm - Fundamentos</h2>
                
                <div class="theory-content">
                    <div class="theory-main-panel">
                        <h3>⚡ Lei de Ohm</h3>
                        <div class="concept-card">
                            <p class="concept-description">
                                A Lei de Ohm estabelece a relação fundamental entre tensão, corrente e resistência elétrica:
                            </p>
                            <div class="formula-display" aria-label="Fórmula: V igual a I vezes R">
                                V = I × R
                            </div>
                            <dl class="definition-list">
                                <dt>V (Volts)</dt>
                                <dd>Diferença de potencial elétrico ou tensão</dd>
                                <dt>I (Ampères)</dt>
                                <dd>Intensidade da corrente elétrica</dd>
                                <dt>R (Ohms)</dt>
                                <dd>Resistência elétrica do material</dd>
                            </dl>
                        </div>
                        
                        <div class="interactive-demo">
                            <h4>Demonstração Interativa</h4>
                            <p>Ajuste os valores para ver como eles se relacionam:</p>
                            <div class="demo-controls">
                                <div class="demo-control">
                                    <label for="demo-voltage">Tensão: <span id="demo-voltage-val">10V</span></label>
                                    <input type="range" id="demo-voltage" min="1" max="20" value="10" class="demo-slider">
                                </div>
                                <div class="demo-control">
                                    <label for="demo-resistance">Resistência: <span id="demo-resistance-val">50Ω</span></label>
                                    <input type="range" id="demo-resistance" min="10" max="100" value="50" class="demo-slider">
                                </div>
                                <div class="demo-result" aria-live="polite">
                                    Corrente: <span id="demo-current">0.2A</span>
                                </div>
                            </div>
                        </div>

                        <div class="concept-card">
                            <h4>🔢 Aplicações Matemáticas</h4>
                            <p>A Lei de Ohm pode ser rearranjada para calcular qualquer uma das três grandezas:</p>
                            <div class="formulas-grid">
                                <div class="formula-item">
                                    <div class="formula-small">V = I × R</div>
                                    <p>Para calcular a tensão</p>
                                </div>
                                <div class="formula-item">
                                    <div class="formula-small">I = V / R</div>
                                    <p>Para calcular a corrente</p>
                                </div>
                                <div class="formula-item">
                                    <div class="formula-small">R = V / I</div>
                                    <p>Para calcular a resistência</p>
                                </div>
                            </div>
                        </div>

                        <div class="concept-card">
                            <h4>💡 Exemplos Práticos</h4>
                            <div class="examples-list">
                                <div class="example-item">
                                    <strong>Lâmpada LED:</strong> 12V, 100Ω → I = 12/100 = 0,12A
                                </div>
                                <div class="example-item">
                                    <strong>Resistor de aquecimento:</strong> 220V, 2A → R = 220/2 = 110Ω
                                </div>
                                <div class="example-item">
                                    <strong>Fonte de alimentação:</strong> 0,5A, 50Ω → V = 0,5×50 = 25V
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Painel Calculadora -->
        <section id="calculator-panel" class="content-panel" role="tabpanel" aria-labelledby="calculator-tab">
            <div class="calculator-container">
                <h2 class="section-title">🧮 Calculadora da Lei de Ohm</h2>
                
                <div class="calc-content">
                    <div class="calc-main-panel">
                        <h3>⚡ Cálculos da Lei de Ohm</h3>
                        <p class="calc-instructions">Preencha <strong>dois valores</strong> e deixe um em branco para calcular:</p>
                        
                        <div class="calc-form">
                            <div class="input-row">
                                <label for="calc-voltage">Tensão (V):</label>
                                <input type="number" id="calc-voltage" placeholder="Digite a tensão" step="0.1">
                            </div>
                            <div class="input-row">
                                <label for="calc-current">Corrente (A):</label>
                                <input type="number" id="calc-current" placeholder="Digite a corrente" step="0.01">
                            </div>
                            <div class="input-row">
                                <label for="calc-resistance">Resistência (Ω):</label>
                                <input type="number" id="calc-resistance" placeholder="Digite a resistência" step="0.1">
                            </div>
                            <button id="calculate-ohm" class="calculate-btn">Calcular</button>
                        </div>
                        <div id="calc-result" class="calc-result" aria-live="polite"></div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Painel Exercícios -->
        <section id="exercises-panel" class="content-panel" role="tabpanel" aria-labelledby="exercises-tab">
            <div class="exercises-container">
                <h2 class="section-title">📝 Exercícios Práticos</h2>
                <p class="exercises-intro">Resolva problemas do cotidiano aplicando matemática e eletricidade:</p>
                
                <div class="exercise-item">
                    <h3 data-text="Problema 1: Conta de Luz Residencial">🏠 Problema 1: Conta de Luz Residencial</h3>
                    <div class="problem-statement" data-text="Uma família consome 350 quilowatt-hora por mês. Se a tarifa é R$ 0,65 por quilowatt-hora, quanto pagará na conta de luz?">
                        <p>Uma família consome 350 kWh por mês. Se a tarifa é R$ 0,65 por kWh, quanto pagará na conta de luz?</p>
                        <div class="problem-data">
                            <strong>Dados:</strong>
                            <ul data-text="Dados do problema: Consumo igual a 350 quilowatt-hora. Tarifa igual a R$ 0,65 por quilowatt-hora">
                                <li>Consumo = 350 kWh</li>
                                <li>Tarifa = R$ 0,65/kWh</li>
                            </ul>
                        </div>
                    </div>
                    <div class="solution-area">
                        <label for="answer1">Sua resposta: R$ </label>
                        <input type="number" id="answer1" step="0.01" placeholder="0,00" aria-label="Digite sua resposta em reais">
                        <button onclick="checkAnswer(1)" class="check-btn" data-text="Verificar resposta">Verificar</button>
                        <div id="feedback1" class="feedback" aria-live="assertive"></div>
                    </div>
                </div>
                
                <div class="exercise-item">
                    <h3 data-text="Problema 2: Lâmpadas em Paralelo">💡 Problema 2: Lâmpadas em Paralelo</h3>
                    <div class="problem-statement" data-text="Três lâmpadas de 60 watts cada estão ligadas em paralelo a 220 volts. Qual a corrente total do circuito?">
                        <p>Três lâmpadas de 60W cada estão ligadas em paralelo a 220V. Qual a corrente total do circuito?</p>
                        <div class="problem-data">
                            <strong>Dados:</strong>
                            <ul data-text="Dados: 3 lâmpadas de 60 watts cada. Tensão 220 volts. Fórmula: P igual a V vezes I, portanto I igual a P dividido por V">
                                <li>3 lâmpadas de 60W cada</li>
                                <li>Tensão = 220V</li>
                                <li>Fórmula: P = V × I → I = P/V</li>
                            </ul>
                        </div>
                    </div>
                    <div class="solution-area">
                        <label for="answer2">Corrente total: </label>
                        <input type="number" id="answer2" step="0.01" placeholder="0,00" aria-label="Digite a corrente em ampères">
                        <span> A</span>
                        <button onclick="checkAnswer(2)" class="check-btn" data-text="Verificar resposta">Verificar</button>
                        <div id="feedback2" class="feedback" aria-live="assertive"></div>
                    </div>
                </div>
            </div>
        </section>

        <!-- Painel Ajuda -->
        <section id="help-panel" class="content-panel" role="tabpanel" aria-labelledby="help-tab">
            <div class="help-container">
                <h2 class="section-title">❓ Central de Ajuda</h2>
                
                <div class="help-topics">
                    <details class="help-topic" data-text="Como usar os recursos de acessibilidade do CircuitoMat">
                        <summary>♿ Como usar os recursos de acessibilidade?</summary>
                        <div class="help-content">
                            <p>O CircuitoMat possui recursos avançados de tecnologia assistiva:</p>
                            <ul data-text="Lista de recursos de acessibilidade">
                                <li><strong>Alto Contraste:</strong> Melhora a visibilidade com fundo escuro e texto claro</li>
                                <li><strong>Fonte Ajustável:</strong> Aumenta ou diminui o tamanho do texto</li>
                                <li><strong>Fonte para Dislexia:</strong> Usa tipografia especial para facilitar a leitura</li>
                                <li><strong>Modo Daltonismo:</strong> Ajusta cores para pessoas com daltonismo</li>
                                <li><strong>Lupa Virtual:</strong> Amplia áreas específicas da tela</li>
                                <li><strong>Guia de Foco:</strong> Destaca o elemento ativo</li>
                                <li><strong>Leitor de Texto:</strong> Lê conteúdo em voz alta</li>
                            </ul>
                        </div>
                    </details>
                    
                    <details class="help-topic" data-text="Como usar o simulador de circuitos elétricos">
                        <summary>🔌 Como usar o simulador?</summary>
                        <div class="help-content" data-text="Instruções passo a passo para usar o simulador">
                            <ol>
                                <li>Escolha o tipo de circuito (série ou paralelo)</li>
                                <li>Ajuste a tensão da fonte usando o controle deslizante</li>
                                <li>Configure os valores dos resistores</li>
                                <li>Clique em "Executar Simulação"</li>
                                <li>Observe os resultados e a explicação matemática</li>
                            </ol>
                        </div>
                    </details>
                    
                    <details class="help-topic" data-text="Atalhos de teclado para navegação">
                        <summary>⌨️ Atalhos de teclado</summary>
                        <div class="help-content">
                            <ul data-text="Lista de atalhos de teclado">
                                <li><kbd>Tab</kbd> - Navegar pelos elementos</li>
                                <li><kbd>Enter</kbd> ou <kbd>Espaço</kbd> - Ativar botões</li>
                                <li><kbd>Setas</kbd> - Navegar entre opções</li>
                                <li><kbd>Esc</kbd> - Fechar painéis</li>
                                <li><kbd>Alt + 1-6</kbd> - Navegar entre seções</li>
                            </ul>
                        </div>
                    </details>
                </div>
            </div>
        </section>
    </main>

    <!-- Notificações para leitores de tela -->
    <div id="screen-reader-announcements" class="sr-only" aria-live="polite" aria-atomic="true"></div>

    <script src="app.js"></script>
</body>
</html>"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_corrigido)

print("✅ HTML corrigido - removido tabs desnecessários e simplificado")