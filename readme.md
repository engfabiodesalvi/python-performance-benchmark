
## 🚀 Análise de Performance Algorítmica: Agrupamento de Vendas em Python

> Autor: Eng. Fabio Toledo Bonemer De Salvi

Este repositório contém o laboratório de testes e otimizações baseado em uma questão 16 da Avaliação Regimental A1 (Curso de Tecnologia em Desenvolvimento de Sistemas). O objetivo do projeto é avaliar diferentes abordagens algorítmicas utilizando estruturas nativas do Python para agrupar dados de vendas por categoria de produto e calcular o faturamento total.
O benchmark foi executado utilizando uma massa de dados comercial real contendo 500.000 registros de vendas distribuídos em 15 categorias exclusivas.

------------------------------
## 📋 Enunciado da Questão 16

Uma equipe de análise de dados está desenvolvendo um sistema para identificar padrões de compra em um conjunto de dados de vendas. Eles precisam agrupar as vendas por categoria de produto e calcular o valor total de vendas para cada categoria.
Considerando a necessidade de alta performance e a utilização de estruturas de dados nativas do Python, qual seria a abordagem mais eficiente? 


* Alternativa Correta (Gabarito): B (questão anulada)
* Apresentado recurso justificando que as alternativas B e D podem apresentar tempos semelhantes dependendo da forma de implementação. 

------------------------------
## 📊 Tabela Comparativa de Performance
Os tempos abaixo foram obtidos diretamente da simulação real do script processando os 500.000 registros :

| Função Executada | Complexidade de Tempo ($Big-O$) | Tempo de Execução | Classificação | Vantagens / Desvantagens |
|---|---|---|---|---|
| alternativa_b2_linha_unica  | $O(N \times K)$ - Quadrática | 1.215,772 ms | 🔴 Mais Lenta | Varre a lista inteira duas vezes para cada categoria. |
| alternativa_b3_otimizada  | $O(N \log N)$ - Linearítmica | 818,009 ms | 🟠 Lenta | Overhead causado pela ordenação de grandes volumes. |
| alternativa_b_pura | $O(N \times K)$ - Quadrática | 512,481 ms | 🟡 Regular | Concisa no código, mas gera loops aninhados ocultos . |
| alternativa_b1_filtragem_separada | $O(N \times K)$ - Quadrática | 440,284 ms | 🟡 Regular | Alto consumo de memória com listas intermediárias. |
| alternativa_b3_groupby_otimizado  | $O(N \log N)$ - Linearítmica | 382,190 ms | 🟡 Regular | Agrupa rápido usando groupby, mas exige ordenação. |
| alternativa_d (Original) | $O(N)$ - Linear | 111,683 ms | 🟢 Rápida | Abordagem clássica e correta do gabarito oficial. |
| alternativa_d_otimizada | $O(N)$ - Linear | 96,478 ms | 🟢 Rápida | Remove o bloco if utilizando o método .setdefault(). |
| alternativa_d_max_otimizada | $O(N)$ - Linear | 86,919 ms | 🚀 Alta Performance | Performance máxima unindo defaultdict e compreensão. |
| alternativa_b1_otimizada | $O(N)$ - Linear | 80,633 ms | 🚀 Alta Performance | Salva o cenário B ao pré-agrupar em tempo linear. |

Onde N é o número de vendas (500.000) e K é o número de categorias (15)

------------------------------
## 🛠️ Análise Detalhada das Funções
## 📥 Grupo da Alternativa D: Abordagem Linear $O(N)$
### 1. alternativa_d (Código Original)

* Abordagem: Utiliza um laço for explícito para percorrer a lista de vendas. Verifica a existência da categoria manualmente usando if categoria not in vendas_por_categoria.
* Análise: É eficiente porque passa pelos dados apenas duas vezes de forma isolada. O uso de dicionários garante que a busca das categorias ocorra instantaneamente.

### 2. alternativa_d_otimizada

* Abordagem: Mantém a estrutura original de loops, mas substitui a checagem manual pelo método interno de dicionários .setdefault(categoria, []).
* Análise: Ao eliminar as instruções de controle if interpretadas em Python, a verificação passa a ocorrer diretamente na camada compilada de C do interpretador, reduzindo o tempo de execução em aproximadamente 13%.

### 3. alternativa_d_max_otimizada

* Abordagem: Utiliza a estrutura especializada defaultdict(list) importada do módulo nativo collections.
* Análise: É a implementação definitiva da alternativa D. O defaultdict não precisa instanciar listas vazias redundantes na memória a cada iteração, e a etapa de sumarização utiliza compreensão de dicionários, que gera um bytecode altamente otimizado pelo interpretador.

------------------------------
## 📥 Grupo da Alternativa B: Compreensões de Listas
### 4. alternativa_b_pura

* Abordagem: Cria um conjunto (set) de categorias e executa uma compreensão de dicionário onde a função sum() recebe uma expressão geradora filtrando as vendas.
* Análise: Embora o código seja conciso e limpo, a performance decai substancialmente para $O(N \times K)$. O interpretador é forçado a re-varrer os 500.000 registros de vendas para cada uma das 15 categorias existentes.

### 5. alternativa_b1_filtragem_separada

* Abordagem: Isola o processo de agrupamento do processo de faturamento utilizando duas compreensões distintas.
* Análise: Mantém o comportamento quadrático lento e adiciona um grave problema de infraestrutura: armazena listas completas de floats dinamicamente na memória RAM antes de somá-las, gerando alto overhead de alocação.

### 6. alternativa_b1_otimizada

* Abordagem: Reestrutura a lógica da alternativa B pré-agrupando os dados de forma linear com defaultdict e usando a compreensão de dicionários apenas na etapa final de fechamento.
* Análise: É o melhor cenário adaptado para a proposta B. Consegue atingir tempo linear $O(N)$ e competir diretamente em velocidade com a versão D máxima otimizada.

### 7. alternativa_b2_linha_unica

* Abordagem: Força a geração dos mesmos dois dicionários de retorno em blocos de compreensões independentes.
* Análise: Tornou-se o algoritmo mais lento do repositório. Ele executa o processo completo de filtragem por categoria duas vezes seguidas, forçando o interpretador a realizar $2 \times N \times K$ checações condicionais na memória.

------------------------------
## 📦 Variações Avançadas: Módulo itertools.groupby

### 8. alternativa_b3_groupby_otimizado

* Abordagem: Utiliza a ferramenta nativa itertools.groupby para agrupar elementos adjacentes idênticos.
* Análise: Para o groupby funcionar, a lista precisa ser previamente ordenada com sorted(). O custo de tempo é dominado pela ordenação linearítmica $O(N \log N)$, tornando o algoritmo mais lento que os loops lineares simples da alternativa D.

### 9. alternativa_b3_otimizada

* Abordagem: Aplica o método de extração operator.itemgetter para extrair tuplas leves contendo apenas (categoria, valor_total) antes de submetê-las à ordenação e agrupamento.
* Análise: Apesar de conceitualmente correta ao aliviar o peso dos objetos ordenados na RAM, a necessidade de converter dicionários em coleções de tuplas e depois iterá-las gerou um overhead acumulado no interpretador, resultando em tempos maiores para este volume específico de dados de teste.

------------------------------
## 💱 Formatação Monetária e Internacionalização (Padrão PT-BR)

Para apresentar os resultados financeiros simulados no formato comercial brasileiro (`R$ 1.234.567,89`), o script implementa e compara três métodos distintos de conversão decimal. A escolha do método impacta diretamente a portabilidade e a arquitetura do software.

### 1. F-String com Substituição Manual (Método Rápido)
* **Código Utilizado:** `f"R$ {total:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")`
* **Como Funciona:** O Python formata o número usando o padrão internacional (vírgula para milhares e ponto para decimais). Em seguida, três métodos `.replace()` em cadeia trocam os caracteres de lugar usando uma variável temporária `"X"`.
* **Vantagem:** Não possui dependências externas e não exige configurações do sistema operacional.
* **Desvantagem:** É um contorno técnico (*gambiarra*) sujeito a falhas caso a string original sofra alterações de layout.

### 2. Módulo `locale` (Método Oficial do Sistema)
* **Código Utilizado:** `locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')` seguido de `locale.currency(total, grouping=True)`
* **Como Funciona:** Altera as variáveis de ambiente da thread atual do Python para responder de acordo com as convenções culturais brasileiras. A função `currency` injeta automaticamente o símbolo `R$` e os separadores corretos.
* **Vantagem:** É o método nativo oficial da linguagem.
* **Desvantagem:** Depende estritamente de a máquina servidora (onde o código está rodando) ter o pacote de idioma `pt_BR.UTF-8` instalado no sistema operacional (Linux/Windows). Pode falhar em containers Docker minimalistas.

### 3. Biblioteca `Babel` (Método Profissional / Escala Web)
* **Código Utilizado:** `format_currency(total, "BRL", locale='pt_BR')`
* **Como Funciona:** Utiliza o banco de dados internacional CLDR (*Common Locale Data Repository*). A própria biblioteca carrega os padrões de formatação de forma isolada, sem tocar nas configurações globais do sistema operacional.
* **Vantagem:** Totalmente portátil e imune ao ambiente. É o padrão da indústria para aplicações web modernas (Django, Flask, FastAPI) que precisam atender múltiplos países simultaneamente.
* **Particularidade Técnica Tratada:** O Babel injeta um caractere de espaço não-quebrável (`\xa0`) entre o símbolo `R$` e o valor. O script trata isso dinamicamente na função `imprime_categoria_total` com a linha `valor_total.replace("\xa0", " ")` para garantir o alinhamento perfeito da tabela de impressão.

------------------------------
## 💡 Conclusão do Estudo
O estudo de caso prova empiricamente que códigos menores e mais concisos (como compreensões de listas em linha única) nem sempre são os mais eficientes. Em cenários comerciais de Big Data, o uso correto de tabelas de espalhamento (Dicionários em $O(N)$) superará loops aninhados ocultos ($O(N \times K)$) por ordens magnas de magnitude.


