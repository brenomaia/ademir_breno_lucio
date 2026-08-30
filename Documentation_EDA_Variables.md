# Documentação do Projeto de Bloco - Análise Exploratória de Dados (EDA)

## 1. Documentação Técnica do Dataset

* **Fonte (Origem do dataset):** O dataset *Customer Support Ticket Dataset* foi extraído da plataforma Kaggle, disponibilizado pelo usuário Suraj (suraj520).
* **Principais características:** O conjunto de dados contém registros de suporte mesclando dados demográficos, metadados operacionais e texto livre. Apresenta variáveis altamente preditivas (`Ticket Description` e `Ticket Type`), redundâncias estruturais (identificadores pessoais e IDs sequenciais) e forte desbalanceamento na variável `Ticket Priority`, que concentra o volume nas categorias de baixa e média prioridade.
* **Motivo de escolha do dataset:** O dataset simula perfeitamente a volumetria e a imprevisibilidade de um sistema real de atendimento ao cliente. A presença de textos descritivos ricos e variáveis categóricas de roteamento viabiliza o treinamento futuro de modelos de NLP (Processamento de Linguagem Natural), ao mesmo tempo em que fornece a complexidade relacional necessária para estruturar os endpoints e a autenticação da API FastAPI.

## 2. Realização da EDA Inicial

Toda a análise foi organizada em um notebook Jupyter com blocos de markdown para documentar as lógicas, as operações e as conclusões extraídas.

* **Compreensão do problema e do dataset:** O objetivo do EDA foi mapear os dados para embasar uma API capaz de receber, classificar e responder tickets automaticamente. Mapeou-se que as colunas descritivas são o núcleo do modelo de IA, enquanto os dados de identificação do cliente servem ao roteamento da API.
* **Inspeção inicial:** A avaliação das colunas revelou que variáveis de identificação (nomes, IDs gerados) apresentam redundância preditiva e não agregam valor estatístico ao modelo. As variáveis `Ticket Description` e `Ticket Type` foram isoladas como as mais importantes para a classificação de intenções.
* **Verificação da qualidade dos dados:** Identificou-se uma quantidade significativa de valores ausentes na coluna `Resolution`. A análise confirmou que este não é um erro de coleta, mas um reflexo da realidade do negócio: chamados com status "aberto" ou "pendente" naturalmente não possuem resolução registrada.
* **Limpeza e preparação dos dados:** Foram aplicadas as seguintes operações logadas no notebook:
    * Preenchimento dos nulos em `Resolution` com a string "Aguardando resolução".
    * Padronização das variáveis categóricas e textuais com os métodos `lowercase()` e `strip()` para evitar a criação de categorias duplicadas no treinamento.
    * Aplicação da função `.drop_duplicates()` para garantir que envios múltiplos do mesmo ticket não causassem distorções de contagem.
* **Análise Univariada:**
    * Utilizou-se métodos de estatística descritiva e histogramas na variável `Customer Age` para mapear o perfil demográfico principal e identificar eventuais outliers ou inconsistências de cadastro.
    * Foram plotados gráficos de barras de `Ticket Priority` para visualizar o desbalanceamento das classes.
    * Gerou-se testes de associação cruzando `Ticket Channel` (canal) e `Ticket Type` (problema) para entender a preferência de contato dos usuários.

## 3. Hipóteses sobre as "Intenções" dos Usuários

Com base nas estatísticas descritivas, no desbalanceamento e nos padrões identificados nos gráficos da EDA, estabelecem-se as seguintes hipóteses:

### Hipótese 1: Urgência e Escolha de Canal (Intenção Crítica)
Os gráficos de associação indicam que usuários com intenções que geram bloqueio total de uso (classificadas como alta prioridade) abandonam os canais assíncronos. A hipótese é que tickets categorizados como "Critical" ou "High" possuem uma forte correlação estatística com a abertura via Chat ou Telefone, enquanto o Email fica restrito a intenções de baixa prioridade.

### Hipótese 2: Complexidade por Faixa Etária (Intenção de Assistência Básica)
A partir do histograma de `Customer Age` e da identificação de outliers nas faixas etárias mais elevadas, hipotetiza-se que clientes mais velhos tendem a abrir tickets predominantemente para o `Ticket Type` de dúvidas de configuração ou produtos ("Product inquiry"). Esses usuários devem gerar intenções mais descritivas e menos técnicas, exigindo do sistema respostas mais detalhadas.

### Hipótese 3: Automação de Baixa Complexidade (Intenção Transacional)
O forte desbalanceamento da variável `Ticket Priority` em favor de tickets de baixa e média prioridade sugere que a esmagadora maioria das intenções dos usuários no dataset trata de problemas repetitivos e rotineiros (como redefinição de senha ou status de cobrança). A hipótese é que essas intenções apresentam baixo desvio padrão nas descrições de texto (`Ticket Description`), tornando-as o alvo ideal para automação primária pela API.
