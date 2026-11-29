# Documento detalhado de desenvolvimento

## 1. Objetivo de engenharia

Construir um motor determinístico, auditável e extensível que converta telemetria de recurso em uma política de degradação graciosa. O núcleo não depende de NumPy; módulos científicos e SMT são opcionais.

## 2. Contrato formal

O problema efetivo é `P=(|S|, epsilon, Tmax, metadata)`. Para orçamento `B in [0,1]`, o operador `M` produz `P'` e `BudgetPolicy`. Invariantes de núcleo:

- domínio: `0 <= B <= 1`;
- monotonicidade: orçamento menor nunca aumenta `max_branches`, horizonte de memória ou resolução;
- segurança: abaixo do piso de emergência, `allow_abandon=True` e `fallback_required=True`;
- auditabilidade: toda transformação gera `DecisionEvent` com `ReasonCode`, entrada, política e marca temporal;
- reprodutibilidade: política pura para os mesmos parâmetros e orçamento;
- conservação semântica: o motor informa perda de resolução e tolerância, sem afirmar equivalência entre `P` e `P'`.

## 3. Arquitetura

- `core/models.py`: tipos imutáveis e validação.
- `core/operator.py`: operador M e máquina de regimes.
- `core/metrics.py`: IREA, regret, entropia e eficiência.
- `core/monitor.py`: telemetria sintética e cota computacional.
- `bio/circuits.py`: toggle switch, repressilator e feed-forward loop.
- `bio/simulator.py`: integrador RK4, classificação de atratores e sweep energético.
- `edge/controller.py`: middleware, injeção de política e log estruturado.
- `edge/pruning.py`: poda determinística e compressão.
- `formal/verifier.py`: checagem exata dos invariantes do núcleo; Z3 opcional.
- `formal/certificates.py`: certificados JSON com hash SHA-256.

## 4. Regimes

| Regime | B | Comportamento |
|---|---:|---|
| NOMINAL | `B >= 0.75` | sem ou mínima degradação |
| CONSERVE | `0.45 <= B < 0.75` | poda moderada e compressão leve |
| STRESS | `0.20 <= B < 0.45` | poda forte, limiar satisficing e memória curta |
| EMERGENCY | `B < 0.20` | fallback obrigatório e abandono permitido |

Os limites são configuração de engenharia, não constantes biológicas.

## 5. Modelo da política

`prune_ratio = clamp((1-B)^shape, 0, max_prune)`. O fator preservado é `1-prune_ratio`. O limiar de aceitação aumenta linearmente com a escassez. A compressão é quantizada para permitir implementação previsível. Histerese é aplicada pelo controlador, não pelo operador puro.

## 6. Módulo bio

Os circuitos implementam EDOs fenomenológicas. A disponibilidade energética multiplica a produção por uma função de saturação `B/(Km+B)`. O integrador RK4 usa passo fixo, útil para reprodutibilidade. Resultados de atrator são aproximações numéricas dependentes de grade, passo, tolerância e condições iniciais. Não são provas de bifurcação.

## 7. Verificação formal

`verify_policy_invariants` testa propriedades concretas. `verify_monotonicity_grid` faz verificação exaustiva numa grade racional finita. Se Z3 estiver instalado, `prove_linear_threshold_bounds` prova limites do mapeamento linear de limiar. Propriedades de EDO não lineares não são declaradas provadas pelo SMT.

## 8. Testes

A suíte cobre validação, regimes, monotonicidade, segurança, métricas, circuitos, simulação, middleware, certificados e comportamento de fallback. Antes de release:

```bash
ruff check src tests
mypy src/gene_budget
pytest --cov=gene_budget --cov-report=term-missing
```

Meta: cobertura de linhas >=90% no núcleo e >=80% global.

## 9. Benchmark e critérios

O overhead deve ser medido por `time.perf_counter_ns`, após aquecimento, com no mínimo 10.000 ciclos. Relatar mediana, p95 e ambiente. O alvo de 0,5 ms é aspiracional e só pode ser alegado na plataforma medida.

## 10. Roadmap

1. v0.1: núcleo, bio estável, edge, certificados e testes. ✅ (implementado)
2. v0.2: A*, beam search e benchmark H0/H1 pré-registrado. ✅ (`search/`)
3. v0.3: importação/exportação SBML e análise de bifurcação com continuação numérica. ✅ parcial (`bio/sbml.py`, `bio/bifurcation.py`)
4. v0.4: hardware real, Raspberry Pi/ESP32 e telemetria energética calibrada. ✅ parcial (`core/telemetry.py` via psutil; hardware pendente)
5. v1.0: API estabilizada, auditoria externa, DOI e dados de replicação.

## 11. Riscos

- confundir energia computacional com energia celular;
- classificar lentidão como transformação do problema;
- extrapolar simulação para biologia;
- esconder custo do controlador;
- usar um único ambiente, semente ou grade;
- declarar `unknown` do SMT como prova.

Cada publicação deve atualizar `CLAIMS_LEDGER.md`.
