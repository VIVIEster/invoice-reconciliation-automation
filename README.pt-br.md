[English](./README.md) · [Português](./README.pt-BR.md)

# Automação de Conciliação de Notas

Estudo de caso sobre a automação de um processo de conciliação baseado em regras, utilizando diferentes fontes de dados operacionais.

Este repositório é uma **reconstrução independente de um tipo de problema que resolvi profissionalmente**. A implementação, os arquivos de exemplo e as regras utilizadas aqui foram recriados com dados sintéticos. Nenhum código da empresa, dado de cliente ou documento proprietário é disponibilizado.

## Contexto

O processo original envolvia verificar se documentos fiscais disponíveis em fontes externas estavam corretamente representados nos sistemas internos utilizados pela operação.

A conferência exigia comparar diferentes relatórios, arquivos estruturados e documentos de apoio, além de tratar exceções como registros ausentes, notas canceladas, XMLs não disponíveis e situações em que os dados existentes não permitiam uma conclusão segura.

Como grande parte desse trabalho era manual, o processo consumia tempo e se tornava difícil de executar de forma padronizada em diferentes empresas e unidades.

## Minha atuação

Participei do processo desde o entendimento do problema até a validação operacional da solução, incluindo:

- análise do fluxo existente;
- identificação das fontes e dependências de dados;
- mapeamento de regras de negócio e exceções;
- definição do comportamento esperado para dados incompletos ou conflitantes;
- apoio à implementação da automação por meio de desenvolvimento assistido por IA;
- definição de critérios de validação;
- testes e comparação dos resultados com referências operacionais;
- documentação de regras e casos excepcionais;
- apoio à implantação e evolução contínua da solução.

## Da conferência manual para um fluxo estruturado

```text
Relatório fiscal externo ─┐
                          │
Relatório do ERP ─────────┼──> Normalização
                          │         ↓
XML das notas ────────────┤     Conciliação
                          │         ↓
Eventos / status ─────────┘   Aplicação de regras
                                    ↓
                                 Validação
                                    ↓
                         ┌──────────┴──────────┐
                         ↓                     ↓
                  Resultado da            Relatório de
                   conciliação              auditoria
```

O objetivo não era apenas localizar diferenças.

A solução também precisava definir **o que poderia ser concluído com segurança a partir das informações disponíveis**, quais casos deveriam seguir para análise humana e quando a ausência de uma informação deveria bloquear o processo ou apenas gerar um aviso.

## Exemplo do modelo de decisão

A demonstração pública utiliza situações sintéticas como:

| Situação | Resultado esperado |
|---|---|
| Registro existente nas duas fontes | Conciliado |
| Registro existente externamente, mas ausente no ERP | Ausente / requer análise |
| Registro existente apenas no ERP | Exceção |
| Nota cancelada | Excluída ou classificada conforme a regra |
| XML necessário não disponível | Evidência insuficiente / análise |
| Divergência entre as fontes | Encaminhada para auditoria |
| Estrutura obrigatória de uma fonte ausente | Processamento bloqueado |

As regras específicas utilizadas no ambiente profissional não são reproduzidas neste repositório.

## Impacto operacional

O projeto profissional que deu origem a este estudo de caso foi colocado em produção e utilizado em diferentes empresas e unidades.

As estimativas operacionais indicaram:

- redução de aproximadamente **50% no tempo de conferência** em um dos grupos de processos;
- redução **superior a 83%** em outro grupo;
- maior padronização dos resultados;
- redução da dependência de conferências repetitivas;
- maior concentração da equipe operacional na análise das exceções.

Esses percentuais são estimativas baseadas no processo operacional e não medições instrumentadas de desempenho.

## Demonstração pública

Este repositório conterá uma implementação simplificada criada especificamente para demonstração.

A demo irá:

1. ler relatórios operacionais sintéticos;
2. normalizar campos e identificadores;
3. interpretar XMLs fictícios de notas;
4. conciliar os registros entre diferentes fontes;
5. aplicar um conjunto reduzido e explícito de regras;
6. separar casos resolvidos automaticamente de exceções;
7. gerar um relatório de conciliação;
8. gerar um relatório de auditoria;
9. validar o comportamento esperado por meio de testes automatizados.

## Estrutura planejada

```text
invoice-reconciliation-automation/
│
├── README.md
├── README.pt-BR.md
│
├── docs/
│   ├── case-study.md
│   ├── architecture.md
│   └── images/
│
├── sample-data/
│   ├── external_report.xlsx
│   ├── erp_report.xlsx
│   └── xml/
│
├── src/
│   └── reconciliation_demo.py
│
├── output/
│   ├── reconciliation_result.xlsx
│   └── audit_report.xlsx
│
├── tests/
│   └── test_reconciliation.py
│
├── requirements.txt
└── .gitignore
```

## Competências demonstradas

`Análise de Processos` · `Regras de Negócio` · `Conciliação de Dados` · `Automação` · `Qualidade de Dados` · `Testes Funcionais` · `Python` · `XML` · `Excel` · `Desenvolvimento assistido por IA`

## Confidencialidade

Este repositório não contém:

- nomes ou identificadores de clientes;
- chaves reais de notas ou documentos fiscais;
- código-fonte pertencente à empresa;
- regras de negócio proprietárias;
- informações de infraestrutura interna;
- arquivos utilizados em produção.

Todos os exemplos públicos são sintéticos e foram criados especificamente para este portfólio.
