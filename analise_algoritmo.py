import random
import locale
import time
from pprint import pprint
from collections import defaultdict
from babel.numbers import format_currency
from itertools import groupby
from operator import itemgetter

# Questão 16: Uma equipe de análise de dados está desenvolvendo um sistema para identificar padrões de compra em um conjunto de dados de vendas.
# Eles precisam agrupar as vendas por categoria de produto e calcular o valor total de vendas para cada categoria.
# Considerando a necessidade de alta performance e a utilização de estruturas de dados nativas do Python, qual seria a abordagem mais eficiente?
# 
# A) Utilizar tuplas para armazenar as vendas e dicionários para agrupar as vendas por categoria, calculando o valor utilizando um laço for. 
# B) Utilizar uma combinação de dicionários e compreensão de listas para a agrupar as vendas por categoria e calcular total de forma concisa e eficiente. 
# C) Utilizar conjuntos para armazenar as categorias de produtos e, em seguida, iterar sobre as vendas, calculando o valor total para cada categoria. 
# D) Utilizar dicionários para agrupar as vendas por categorias e calcular o valor total, utilizando a função sum() para somar os valores. 
# E) Utilizar listas para armazenar as vendas e iterar sobre elas, calculando o valor total para cada categria.


def alternativa_d(vendas):

    # Início do processamento
    inicio = time.perf_counter()

    # Dicionário para a armazenar a lista de valores totais por categoria
    vendas_por_categoria = {}    

    # 1. Agrupa os valores totais de cada venda na sua respectiva categoria
    for venda in vendas:

        categoria = venda["categoria"]
        valor_total = venda["valor_total"]


        # Cria a lista para a categoria se ela ainda não existir
        if categoria not in vendas_por_categoria:
            vendas_por_categoria[categoria] = []

        vendas_por_categoria[categoria].append(valor_total)

    # Dicionário final para armazenar o resultado da soma
    faturamento_por_categoria = {}

    # 2. Calcula o valor total de cada categoria utilizando a função sum()
    for categoria, valores in vendas_por_categoria.items():

        # Sumariza os valores e arredonda para 2 casas decimais
        faturamento_por_categoria[categoria] = round(sum(valores), 2)

    # Final do processamento
    fim = time.perf_counter()

    tempo = {
        "inicio": inicio,
        "fim": fim,
        "total": fim - inicio
    }    

    return vendas_por_categoria, faturamento_por_categoria, tempo

def alternativa_d_otimizada(vendas):

    # Início do processamento
    inicio = time.perf_counter()

    # Dicionário para armazenar a lista de valores totais por categoria
    vendas_por_categoria = {}    

    # 1. Agrupa os valores mantendo a estrutura original, mas elimina o "if" lento
    for venda in vendas:
        categoria = venda["categoria"]
        # O setdefault busca a chave; se não existir, cria a lista vazia em O(1)
        vendas_por_categoria.setdefault(categoria, []).append(venda["valor_total"])

    # Dicionário final para armazenar o resultado da soma
    faturamento_por_categoria = {}

    # 2. Otimização com map: delega o loop de soma para o interpretador em C
    # Mantém a originalidade de usar o sum() por categoria
    for categoria, valores in vendas_por_categoria.items():
        faturamento_por_categoria[categoria] = round(sum(valores), 2)

    # Final do processamento
    fim = time.perf_counter()

    tempo = {
        "inicio": inicio,
        "fim": fim,
        "total": fim - inicio
    }    

    return vendas_por_categoria, faturamento_por_categoria, tempo

def alternativa_d_max_otimizada(vendas):
    # Início do processamento
    inicio = time.perf_counter()

    # Otimização Máxima 1: Inicializa um dicionário especializado em listas
    vendas_por_categoria = defaultdict(list)    

    # 1. Agrupa os valores sem nenhuma checagem ou criação redundante na memória
    for venda in vendas:
        vendas_por_categoria[venda["categoria"]].append(venda["valor_total"])

    # 2. Otimização Máxima 2: Compreensão de dicionário para a soma
    # Mais rápido que o loop for manual porque o bytecode do Python otimiza compreensões
    faturamento_por_categoria = {
        categoria: round(sum(valores), 2)
        for categoria, valores in vendas_por_categoria.items()
    }

    # Final do processamento
    fim = time.perf_counter()

    tempo = {
        "inicio": inicio,
        "fim": fim,
        "total": fim - inicio
    }    

    # Convertemos de volta para dict comum apenas para manter o tipo de retorno idêntico
    return dict(vendas_por_categoria), faturamento_por_categoria, tempo

def alternativa_b_pura(vendas):
    # Início do processamento
    inicio = time.perf_counter()

    # 1. Obtém as categorias únicas usando um set (conjunto)
    categorias = {venda["categoria"] for venda in vendas}

    # 2. Alternativa B: Agrupa e calcula o faturamento usando compreensão de dicionário e lista
    # Para cada categoria, uma compreensão de lista filtra e extrai os valores correspondentes
    faturamento_por_categoria = {
        categoria: round(sum(venda["valor_total"] for venda in vendas if venda["categoria"] == categoria), 2)
        for categoria in categorias
    }

    # Final do processamento
    fim = time.perf_counter()

    tempo = {
        "inicio": inicio,
        "fim": fim,
        "total": fim - inicio
    }    

    # Como a alternativa B calcula o total diretamente de forma concisa,
    # não geramos um dicionário intermediário de listas como na alternativa D.
    return faturamento_por_categoria, tempo

def alternativa_b1_filtragem_separada(vendas):
    # Esta função realiza o agrupamento por compreensão de listas em uma etapa e a soma em outra.

    inicio = time.perf_counter()

    # Obtém categorias únicas
    categorias = {venda["categoria"] for venda in vendas}

    # Agrupa os valores totais por categoria usando compreensão de lista
    vendas_por_categoria = {
        cat: [v["valor_total"] for v in vendas if v["categoria"] == cat]
        for cat in categorias
    }

    # Calcula o faturamento somando as listas geradas
    faturamento_por_categoria = {
        cat: round(sum(valores), 2)
        for cat, valores in vendas_por_categoria.items()
    }

    fim = time.perf_counter()
    tempo = {"inicio": inicio, "fim": fim, "total": fim - inicio}

    return vendas_por_categoria, faturamento_por_categoria, tempo

def alternativa_b1_otimizada(vendas):

    inicio = time.perf_counter()

    # Otimização 1: Agrupamento em O(N) usando defaultdict
    vendas_por_categoria = defaultdict(list)
    for v in vendas:
        vendas_por_categoria[v["categoria"]].append(v["valor_total"])

    # Otimização 2: Compreensão de dicionário direta sobre os dados já agrupados
    faturamento_por_categoria = {
        cat: round(sum(valores), 2)
        for cat, valores in vendas_por_categoria.items()
    }

    fim = time.perf_counter()
    tempo = {"inicio": inicio, "fim": fim, "total": fim - inicio}

    # Retorna o dicionário padrão convertendo o defaultdict
    return dict(vendas_por_categoria), faturamento_por_categoria, tempo

def alternativa_b2_linha_unica(vendas):
    # Esta versão calcula o faturamento diretamente. Para manter o mesmo retorno da alternativa D, ela reconstrói o dicionário de listas separadamente através de outra compreensão.
    # Se analisarmos o código da Variação 2, ele realiza o processo de varredura completa da lista duas vezes para cada categoria.

    inicio = time.perf_counter()

    categorias = {venda["categoria"] for venda in vendas}

    # Calcula o faturamento diretamente usando expressão geradora interna
    faturamento_por_categoria = {
        cat: round(sum(v["valor_total"] for v in vendas if v["categoria"] == cat), 2)
        for cat in categorias
    }

    # Reconstrói o formato de vendas_por_categoria exigido no retorno
    vendas_por_categoria = {
        cat: [v["valor_total"] for v in vendas if v["categoria"] == cat]
        for cat in categorias
    }

    fim = time.perf_counter()
    tempo = {"inicio": inicio, "fim": fim, "total": fim - inicio}

    return vendas_por_categoria, faturamento_por_categoria, tempo
    
def alternativa_b3_groupby_otimizado(vendas):
    #Esta opção utiliza o itertools.groupby. Ela gera as listas e as somas utilizando compreensões de forma muito mais rápida, pois ordena os dados previamente.   

    inicio = time.perf_counter()

    # Ordenação obrigatória para o funcionamento do groupby
    vendas_ordenadas = sorted(vendas, key=lambda x: x["categoria"])

    vendas_por_categoria = {}
    faturamento_por_categoria = {}

    # Agrupa e calcula usando compreensão de lista sobre os grupos
    for categoria, grupo in groupby(vendas_ordenadas, key=lambda x: x["categoria"]):
        # Extrai os valores do grupo atual em uma lista por compreensão
        valores = [venda["valor_total"] for venda in grupo]
        
        vendas_por_categoria[categoria] = valores
        faturamento_por_categoria[categoria] = round(sum(valores), 2)

    fim = time.perf_counter()
    tempo = {"inicio": inicio, "fim": fim, "total": fim - inicio}

    return vendas_por_categoria, faturamento_por_categoria, tempo
     
def alternativa_b3_otimizada(vendas):
    inicio = time.perf_counter()

    # Otimização 1: Extrai e ordena apenas os pares essenciais (categoria, valor)
    # itemgetter é implementado em C e é muito mais rápido que funções lambda
    extrator = itemgetter("categoria", "valor_total")
    dados_essenciais = sorted((extrator(v) for v in vendas), key=itemgetter(0))

    vendas_por_categoria = {}
    faturamento_por_categoria = {}

    # Otimização 2: O groupby agora itera sobre tuplas leves indexadas na memória
    for categoria, grupo in groupby(dados_essenciais, key=itemgetter(0)):
        # Extrai os valores diretamente da tupla (cat, valor) -> v[1]
        valores = [v[1] for v in grupo]
        
        vendas_por_categoria[categoria] = valores
        faturamento_por_categoria[categoria] = round(sum(valores), 2)

    fim = time.perf_counter()
    tempo = {"inicio": inicio, "fim": fim, "total": fim - inicio}

    return vendas_por_categoria, faturamento_por_categoria, tempo

# Imprime a soma dos valores das vendas agrupados por categoria
def imprime_total_vendas_categoria(alternativa, categorias, faturamento_por_categoria, padrao_decimal = 1):

    imprime_conversao_1 = False
    imprime_conversao_2 = False
    imprime_conversao_3 = False

    match padrao_decimal:
        case 1:
            imprime_conversao_1 = True
        case 2:
            imprime_conversao_2 = True
        case 3:
            imprime_conversao_3 = True
        case _:
            imprime_conversao_1 = True
    
    print("---------------------------")
    print(f"{alternativa} - Valor total por categoria")
    # print("\n")
    # Conversão do formato decimal americano para o formato decimal brasilero
    # print("Conversão do formato decimal americano para o formato decimal brasilero")
    # print("\n")

    if (imprime_conversao_1):
        # 1 - Padrão decimal brasileiro - Usando a f-string- Método Rápido e Manual
        # print(f"Padrão decimal brasileiro - Usando a f-string - Método Rápido e Manual")
        # print("\n")

        for categoria, total in faturamento_por_categoria.items():  
            # Utilizar , e . antes de 2f para adicionar as separações de milhar e decimal
            # Depois utilizar .replace() para substituir "," para "X", "." para "," e "X" para "." 
            total_formatado =  f"R$ {total:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")    
            imprime_categoria_total(categoria, total_formatado, categorias, faturamento_por_categoria)
            
        # print("\n")   

    if (imprime_conversao_2):
        # 2 - Padrão decimal brasileiro - Usando o Módulo Locale - Método Oficial e Automático        
        # print(f"Padrão decimal brasileiro - Usando o Módulo Locale - Método Oficial e Automático")
        print("\n")

        # Define a localização para o padrão brasileiro
        locale.setlocale(locale.LC_ALL, 'pt_BR.UFT-8')

        for categoria, total in faturamento_por_categoria.items():  
            # O parâmetro grouping=True ativa o separador de milhar
            total_formatado =  locale.currency(total, grouping=True)    
            imprime_categoria_total(categoria, total_formatado, categorias, faturamento_por_categoria)

        # print("\n")   

    if (imprime_conversao_3):
        # 3 - Padrão decimal brasileiro - Usando a Biblioteca Babel - Ideal para Web/Projetos Grandes
        # print(f"Padrão decimal brasileiro - Usando a Biblioteca Babel - Ideal para Web/Projetos Grandes")
        #print("\n")

        for categoria, total in faturamento_por_categoria.items():
            # Formata diretamente para a moeda desejada
            total_formatado = format_currency(total, "BRL", locale='pt_BR')      
            imprime_categoria_total(categoria, total_formatado, categorias, faturamento_por_categoria)
        
        # print("\n")    

    print("---------------------------")  

# Imprime tempo processamento da alternativa
def imprime_tempo_alternativa(alternativa, tempo, descricao):
    print(f"> {alternativa:<25.25}: {f"{tempo * 1e3:,.3f}":>10} milissegundos | {descricao}")

# Imprime categoria e valor total formatado
def imprime_categoria_total(categoria, valor_total, categorias, faturamento_por_categoria):
    largura_categoria = max(len(item_categoria) for item_categoria in categorias) + 1
    largura_maior_valor_total = max(len(f"{valor:,.2f}") for valor in faturamento_por_categoria.values())

    # Espaço Não-Quebrável (Non-Breaking Space - \xa0) inserido pelo Babel
    if (valor_total.find("\xa0", 0)):
        valor_total = valor_total.replace("\xa0", " ") 

    posicao_espaco = valor_total.find(" ", 0) 
    # print(posicao_espaco)
    
    # print(f"- {categoria:{largura_categoria}}: {valor_total[:posicao_espaco]}")
    print(f"- {categoria:{largura_categoria}}: {valor_total[:posicao_espaco]}{valor_total[posicao_espaco + 1:]:>{largura_maior_valor_total + 1}}")    

# Lista com 15 categorias
categorias = [
    "Eletronicos",
    "Informatica",
    "Livros",
    "Moveis",
    "Telefonia",
    "Automotivo",
    "Brinquedos",
    "Esportes",
    "Ferramentas",
    "Moda",
    "Saude",
    "Beleza",
    "Alimentos",
    "Pet",
    "Papelaria"
]
# print(type(categorias))

# Dicionário de produtos 20 produtos por categoria
produtos_por_categoria = {
    "Eletronicos": [
        "Smart TV 4K 55 polegadas", "Soundbar Bluetooth 200W", "Caixa de Som Inteligente com Alexa",
        "Fone de Ouvido Noise Cancelling", "Home Theater 5.1", "Projetor Portátil Full HD",
        "Conversor Digital de TV", "Microfone Condensador USB", "Carregador Portátil 20000mAh",
        "Câmera de Segurança Wi-Fi", "Smartwatch com GPS", "Rádio Relógio Digital",
        "Gravador de Voz Digital", "Pilhas Recarregáveis AA (4 un)", "Receiver de Áudio",
        "Mini System Bluetooth", "Amplificador de Som", "Fone de Ouvido In-Ear sem fio",
        "Cabo HDMI 2.1 2 metros", "Antena Digital Interna"
    ],
    "Informatica": [
        "Notebook Core i7 16GB RAM", "Monitor Gamer UltraWide 29", "Teclado Mecânico RGB",
        "Mouse Óptico Sem Fio", "SSD Interno 1TB NVMe", "Memória RAM DDR4 8GB",
        "Placa de Vídeo RTX 4060", "Roteador Wi-Fi 6 Mesh", "Impressora Multifuncional Tanque de Tinta",
        "HD Externo Portátil 2TB", "Webcam Full HD 1080p", "Gabinete Gamer com LED",
        "Cooler para Processador", "Filtro de Linha 6 Tomadas", "Base Cooler para Notebook",
        "Cabo de Rede Cat6 5m", "Pendrive 64GB USB 3.0", "Hub USB-C 4 Portas",
        "Headset Gamer com Microfone", "Suporte Articulado para Monitor"
    ],
    "Livros": [
        "O Senhor dos Anéis (Volume Único)", "Hábitos Atômicos", "A Garota do Lago",
        "Pai Rico, Pai Pobre", "Corte de Espinhos e Rosas", "A Revolução dos Bichos",
        "1984", "Os Sete Maridos de Evelyn Hugo", "Mulheres que Correm com os Lobos",
        "O Homem mais Rico da Babilônia", "A Sutil Arte de Ligar o Foda-se", "É Assim que Acaba",
        "Duna", "O Poder do Hábito", "Rápido e Devagar",
        "Mindset: A Nova Psicologia do Sucesso", "Flores para Algernon", "Mais Esperto que o Diabo",
        "O Alquimista", "Antifrágil"
    ],
    "Moveis": [
        "Guarda-Roupas Casal 6 Portas", "Cama Box Casal com Colchão", "Sofá Retrátil e Reclinável 3 Lugares",
        "Mesa de Jantar 4 Cadeiras", "Painel para TV até 65 polegadas", "Cadeira de Escritório Ergonômica",
        "Escrivaninha em L", "Armário de Cozinha Compacto", "Cômoda 5 Gavetas",
        "Mesa de Cabeceira 2 Gavetas", "Estante de Livros 5 Prateleiras", "Sapateira Espelhada",
        "Buffet Aparador para Sala", "Poltrona Decorativa", "Mesa de Centro para Sala",
        "Banquete Alta para Balcão", "Puff Baú Organizador", "Arara de Roupas de Ferro",
        "Cristaleira de Vidro", "Balcão de Pia 120cm"
    ],
    "Telefonia": [
        "Smartphone Android 128GB", "iPhone 256GB", "Celular de Botão para Idoso",
        "Telefone Sem Fio com Ramal", "Carregador de Parede Turbo 30W", "Cabo USB-C para Lightning",
        "Película de Vidro 3D", "Capa Antishock Transparente", "Suporte de Celular para Carro",
        "Carregador por Indução Sem Fio", "Tripé para Celular com Ring Light", "Cartão de Memória MicroSD 128GB",
        "Suporte de Celular de Mesa", "Lente de Câmera para Celular", "Braçadeira de Celular para Corrida",
        "Adaptador de Fone P2 para USB-C", "Película de Privacidade", "Grip de Celular (PopSocket)",
        "Kit de Limpeza para Tela", "Bateria de Reposição Smartphone"
    ],
    "Automotivo": [
        "Pneu Aro 14", "Óleo de Motor 5W30 Sintético", "Bateria Automotiva 60Ah",
        "Jogo de Tapetes de Borracha", "Palheta de Limpador de Para-brisa", "Som Automotivo Bluetooth MP3",
        "Capa de Banco em Couro Ecológico", "Cera Automotiva Cristalizadora", "Pretinho para Pneus",
        "Aromatizante de Carro (Cheirinho)", "Lâmpada LED para Farol H4", "Macaco Hidráulico Jacaré",
        "Chave de Roda Cruz", "Aspirador de Pó Automotivo 12V", "Suporte de Bicicleta para Carro",
        "Aditivo para Radiador", "Calota Aro 15 Grafite", "Compressor de Ar Portátil 12V",
        "Cabo de Chupeta para Bateria", "Capa Protetora para Carro Impermeável"
    ],
    "Brinquedos": [
        "Blocos de Montar LEGO Classic", "Boneca Barbie Profissões", "Carrinho de Controle Remoto Speed",
        "Jogo de Tabuleiro Banco Imobiliário", "Massinha de Modelar Play-Doh (Kit)", "Quebra-Cabeça 1000 Peças",
        "Urso de Pelúcia Grande", "Pista de Carrinhos Hot Wheels", "Boneco Articulado de Super-Herói",
        "Lança Dardos Nerf Elite", "Cozinha Infantil de Brinquedo", "Cubo Mágico Profissional",
        "Patins Quad Retrô Adjustável", "Bola de Futebol Infantil", "Walkie Talkie Infantil",
        "Microfone Musical com Pedestal", "Kit de Mágica Júnior", "Ioiô Profissional com Rolamento",
        "Dinossauro com Som e Movimento", "Piscina de Bolinhas Inflável"
    ],
    "Esportes": [
        "Bola de Futebol de Campo", "Tapete de Yoga em EVA", "Par de Halteres 3kg",
        "Bicicleta Aro 29 21 Marchas", "Tênis de Corrida Amortecido", "Garrafa Térmica Esportiva 750ml",
        "Corda de Pular com Contador", "Kit de Elásticos Extensores (Mini Bands)", "Mochila de Hidratação",
        "Óculos de Natação Antiembaçante", "Raquete de Beach Tennis", "Luva de Boxe 12oz",
        "Prancha de Bodyboard", "Camisa Térmica Segunda Pele", "Monitor Cardíaco de Pulso",
        "Kit de Proteção (Capacete e Joelheira)", "Saco de Pancadas 1 metro", "Bomba de Encher Bola",
        "Joelheira de Compressão", "Rede de Vôlei Portátil"
    ],
    "Ferramentas": [
        "Furadeira e Parafusadeira de Impacto", "Jogo de Chaves de Fenda e Philips (6 pçs)", "Martelo Unha com Cabo de Fibra",
        "Alicate Universal 8 polegadas", "Trena Métrica de 5 metros", "Nível de Bolha de Alumínio",
        "Serra Tico-Tico Elétrica", "Esmerilhadeira Angular", "Caixa Organizadora de Ferramentas",
        "Chave Inglesa Ajustável 10", "Jogo de Chaves Allen (9 pçs)", "Estilete Profissional Emborrachado",
        "Arco de Serra para Metal", "Maleta com Jogo de Soquetes", "Ferro de Solda Elétrico",
        "Lanterna de Cabeça LED", "Grampeador de Tapeceiro", "Pistola de Cola Quente Bivolt",
        "Fita Isolante Preta 20m", "Máscara de Solda Automática"
    ],
    "Moda": [
        "Calça Jeans Masculina Slim", "Camiseta Algodão Básica", "Vestido Midi Estampado",
        "Jaqueta Corta-Vento Unissex", "Moletom Canguru com Capuz", "Tênis Casual Branco",
        "Meia Cano Alto Esportiva (3 pares)", "Cinto de Couro Legítimo", "Óculos de Sol Proteção UV",
        "Bolsa Transversal Feminina", "Boné Aba Curva Snapback", "Relógio Analógico de Pulso",
        "Shorts de Tactel Praia", "Camisa Polo Piquet", "Blusa de Tricô Feminina",
        "Pijama Longo de Inverno", "Cueca Boxer de Microfibra (3 un)", "Sandália Rasteirinha",
        "Cachecol de Lã Macio", "Brinco de Argola Folheado"
    ],
    "Saude": [
        "Aparelho de Pressão Digital de Pulso", "Termômetro Digital Infravermelho", "Inalador Nebulizador Portátil",
        "Medidor de Glicose (Kit)", "Suplemento de Vitamina C 1000mg", "Ômega 3 Cápsulas (Kit)",
        "Colágeno Hidrolisado em Pó", "Máscara Descartável Tripla (50 un)", "Álcool em Gel 70% 500ml",
        "Almofada Ortopédica para Assento", "Balança Digital de Banheiro", "Massageador Elétrico de Pescoço",
        "Faixa Elástica Postural", "Protetor Auricular de Silicone", "Kit de Primeiros Socorros",
        "Suporte de Soro Portátil", "Pilhas para Aparelho Auditivo", "Gel Massageador de Arnica",
        "Sabonete Líquido Antisséptico", "Umidificador de Ar Ultrassônico"
    ],
    "Beleza": [
        "Secador de Cabelo Profissional Tourmaline", "Prancha Alisadora de Cerâmica", "Batom Líquido Matte",
        "Base Fluida Facial Alta Cobertura", "Paleta de Sombras 12 Cores", "Protetor Solar Facial FPS 60",
        "Sérum Facial de Ácido Hialurônico", "Água Micelar de Limpeza 400ml", "Máscara de Cílios Volume Máximo",
        "Óleo Capar de Argan", "Perfume Importado Masculino 100ml", "Perfume Floral Feminino 80ml",
        "Kit de Pincéis de Maquiagem (10 pçs)", "Esmalte Cremoso Cores Variadas", "Creme Hidratante Corporal 400ml",
        "Modelador de Cachos Automático", "Esfoliante Labial de Mel", "Shampoo e Condicionador Reconstrutor",
        "Creme de Pentear Cachos Definidos", "Fixador de Maquiagem em Spray"
    ],
    "Alimentos": [
        "Arroz Tipo 1 Pacote 5kg", "Feijão Carioca Tipo 1 1kg", "Café Torrado e Moído Vácuo 500g",
        "Azeite de Oliva Extra Virgem 500ml", "Macarrão Espaguete Grano Duro 500g", "Açúcar Refinado 1kg",
        "Sal Refinado Iodado 1kg", "Óleo de Soja Pet 900ml", "Leite Integral UHT 1L",
        "Molho de Tomate Sachê 300g", "Biscoito Recheado Chocolate", "Chocolate em Barra Amargo 70%",
        "Atum Ralado em Óleo Lata", "Milho Verde em Conserva Lata", "Aveia em Flocos Finos",
        "Cereal Matinal de Milho", "Maionese Tradicional Pote", "Farofa Pronta de Mandioca",
        "Suco de Uva Integral 1L", "Geleia de Morango Pote"
    ],
    "Pet": [
        "Ração para Cães Adultos Frango 15kg", "Ração para Gatos Castrados Salmão 3kg", "Areia Sanitária para Gatos 4kg",
        "Petisco Bifinho para Cães Carne", "Brinquedo Mordedor de Borracha", "Arranhador para Gatos de Papelão",
        "Cama Pet Lavável Tamanho M", "Shampoo Neutro para Cães e Gatos", "Coleira Peitoral com Guia",
        "Comedouro Inox Antiderrapante", "Caixa de Transporte para Viagem", "Tapete Higiênico para Cães (30 un)",
        "Escova para Pentear Pelos Mortos", "Cortador de Unha Pet", "Antipulgas e Carrapatos Mastigável",
        "Educador Sanitário (Xixi Pode/Não Pode)", "Sachê de Ração Úmida para Gatos", "Ração para Pássaros Calopsita",
        "Condicionador Desembaraçante Pet", "Grama para Gatos (Vasinho)"
    ],
    "Papelaria": [
        "Caderno Universitário 10 Matérias", "Caneta Esferográfica Azul (Caixa 50 un)", "Lápis de Cor de 24 Cores",
        "Borracha Branca com Cinta (2 un)", "Apontador com Depósito", "Lapiseira 0.7mm Confortável",
        "Grafite 0.7mm HB (Tubo)", "Bloco de Notas Autoadesivas (Post-it)", "Marcador de Texto Fluorescente (Kit)",
        "Grampeador de Mesa para 20 folhas", "Tesoura Escolar Sem Ponta", "Cola Branca Líquida 90g",
        "Fita Adesiva Transparente Larga", "Pasta Sanfonada 12 Divisórias", "Papel Sulfite A4 75g (500 folhas)",
        "Agenda Diária Anual", "Estojo Escolar Duplo", "Clips de Papel Galvanizado 2/0",
        "Régua de Alumínio 30cm", "Calculadora Científica Escolar"
    ]
}
# print(type(produtos_por_categoria))


# Lista de vendas
vendas = list()

for id in range(500_000):

    random_categoria = random.choice(categorias)
    random_produto = random.choice(produtos_por_categoria[random_categoria])
    # print(f"{id} - Categoria: {random_categoria}, Produto: {random_produto}")

    random_quantidade = random.randint(1, 10)

    random_preco = round(random.uniform(10, 5000), 2)
    # random_1 = round(random_preco, 2)
    # print(f"Preço: {random_preco} {random_1}")

    vendas.append(
        {
            "id_venda": id,
            "categoria": random_categoria,
            "produto": random_produto,
            "cliente_id": random.randint(1, 100000),
            "quantidade": random_quantidade,
            "valor_unitario": random_preco,
            "valor_total": round(random_quantidade * random_preco, 2)
        }
    )

# pprint(vendas, sort_dicts=False)    

# pprint(alternativa_d(vendas), sort_dicts=False)

# Exibe o resultado final na tela
print("\n")
print("Alternativas:")

vendas_por_categoria_d, faturamento_por_categoria_d, tempo_d = alternativa_d(vendas)
vendas_por_categoria_d_oti, faturamento_por_categoria_d_oti, tempo_d_oti = alternativa_d_otimizada(vendas)
vendas_por_categoria_d_max_oti, faturamento_por_categoria_d_max_oti, tempo_d_max_oti = alternativa_d_max_otimizada(vendas)

faturamento_por_categoria_b, tempo_b_pura = alternativa_b_pura(vendas)

vendas_por_categoria_b1, faturamento_por_categoria_b1, tempo_b1 = alternativa_b1_filtragem_separada(vendas)
vendas_por_categoria_b1_oti, faturamento_por_categoria_b1_oti, tempo_b1_oti = alternativa_b1_otimizada(vendas)

vendas_por_categoria_b2, faturamento_por_categoria_b2, tempo_b2 = alternativa_b2_linha_unica(vendas)

vendas_por_categoria_b3, faturamento_por_categoria_b3, tempo_b3 = alternativa_b3_groupby_otimizado(vendas)
vendas_por_categoria_b3_oti, faturamento_por_categoria_b3_oti, tempo_b3_oti = alternativa_b3_otimizada(vendas)

#print(f"- Processamento: {f"{tempo_d["total"] * 1e3:,.3f}".replace(",", "X").replace(".", ",").replace("X", ".")} milissegundos")

# Ordem de Processamento: O(N) - Linear
imprime_tempo_alternativa("D", tempo_d["total"], "Ordem O(N) - Linear")

# Ordem de Processamento: O(N) - Linear
imprime_tempo_alternativa("D otimizada", tempo_d_oti["total"], "Ordem O(N) - Linear")

# Ordem de Processamento: O(N) - Linear
imprime_tempo_alternativa("D max otimizada", tempo_d_max_oti["total"], "Ordem O(N) - Linear")

# Ordem de Processamento: O(N x K) - Quadrática/Polinomial (onde K é o número de categorias únicas).
imprime_tempo_alternativa("B pura (B2 otimizada)", tempo_b_pura["total"], "Ordem O(N x K) - Quadrática/Polinomial (onde K é o número de categorias únicas)")

# Ordem de Processamento: O(N x K) - Quadrática/Polinomial
imprime_tempo_alternativa("B1 filtragem separada", tempo_b1["total"], "Ordem O(N x K) - Quadrática/Polinomial")

# Ordem de Processamento: O(N) - Linear
imprime_tempo_alternativa("B1 otimizada", tempo_b1_oti["total"], "Ordem O(N) - Linear")

# Ordem de Processamento: O(N x K) - Quadrática/Polinomial
# Realiza o prcesso de varredura completa da lista duas vezes para cada categoria.
imprime_tempo_alternativa("B2 Linha única", tempo_b2["total"], "Ordem O(N x K) - Quadrática/Polinomial (onde K é o número de categorias únicas)")

# Ordem de Processamento: O(N log N) - Linearitmica
imprime_tempo_alternativa("B3 otimizada com groupby", tempo_b3["total"], "Ordem O(N log N) - Linearitmica")

# Ordem de Processamento: O(N log N) - Linearitmica com redução drástica na constante de tempo
imprime_tempo_alternativa("B3 otimizada", tempo_b3_oti["total"], "Ordem O(N log N) - Linearitmica com redução drástica na constante de tempo")

# Impressão dos dados da soma das compras agrupadas por categoria

# 1 - Padrão decimal brasileiro - Usando a f-string- Método Rápido e Manual
# 2 - Padrão decimal brasileiro - Usando o Módulo Locale - Método Oficial e Automático
# 3 - Padrão decimal brasileiro - Usando a Biblioteca Babel - Ideal para Web/Projetos Grandes
tipo_padrao = 3

imprime_total_vendas_categoria("D", categorias, faturamento_por_categoria_d, tipo_padrao)
imprime_total_vendas_categoria("D otimizada", categorias, faturamento_por_categoria_d_oti, tipo_padrao)
imprime_total_vendas_categoria("D max otimizada", categorias, faturamento_por_categoria_d_max_oti, tipo_padrao)
imprime_total_vendas_categoria("B pura (B2 otimizada)", categorias, faturamento_por_categoria_b, tipo_padrao)
imprime_total_vendas_categoria("B1 filtragem separada", categorias, faturamento_por_categoria_b1, tipo_padrao)
imprime_total_vendas_categoria("B1 otimizada", categorias, faturamento_por_categoria_b1_oti, tipo_padrao)
imprime_total_vendas_categoria("B2 Linha única", categorias, faturamento_por_categoria_b2, tipo_padrao)
imprime_total_vendas_categoria("B3 otimizada com groupby", categorias, faturamento_por_categoria_b3, tipo_padrao)
imprime_total_vendas_categoria("B3 otimizada", categorias, faturamento_por_categoria_b3_oti, tipo_padrao)

# imprime_cabecalho = True
# imprime_conversao_1 = True
# imprime_conversao_2 = True
# imprime_conversao_3 = True

# if (imprime_cabecalho):
#     print("\n")
#     print("Valor total por categoria:")
#     print("\n")
#     # Conversão do formato decimal americano para o formato decimal brasilero
#     print("Conversão do formato decimal americano para o formato decimal brasilero")
#     print("\n")

# if (imprime_conversao_1):
#     # 1 - Padrão decimal brasileiro - Usando a f-string- Método Rápido e Manual
#     print(f"1 - Padrão decimal brasileiro - Usando a f-string - Método Rápido e Manual")
#     print("\n")

#     for categoria, total in faturamento_por_categoria.items():  
#         # Utilizar , e . antes de 2f para adicionar as separações de milhar e decimal
#         # Depois utilizar .replace() para substituir "," para "X", "." para "," e "X" para "." 
#         total_formatado =  f"R$ {total:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")    
#         imprime_categoria_total(categoria, total_formatado)
        
#         print("\n")   

# if (imprime_conversao_2):
#     # 2 - Padrão decimal brasileiro - Usando o Módulo Locale - Método Oficial e Automático
#     print(f"2 - Padrão decimal brasileiro - Usando o Módulo Locale - Método Oficial e Automático")
#     print("\n")

#     # Define a localização para o padrão brasileiro
#     locale.setlocale(locale.LC_ALL, 'pt_BR.UFT-8')

#     for categoria, total in faturamento_por_categoria.items():  
#         # O parâmetro grouping=True ativa o separador de milhar
#         total_formatado =  locale.currency(total, grouping=True)    
#         imprime_categoria_total(categoria, total_formatado)

#     print("\n")   

# if (imprime_conversao_3):
#     # 3 - Padrão decimal brasileiro - Usando a Biblioteca Babel - Ideal para Web/Projetos Grandes
#     print(f"3 - Padrão decimal brasileiro - Usando a Biblioteca Babel - Ideal para Web/Projetos Grandes")
#     print("\n")

#     for categoria, total in faturamento_por_categoria.items():
#         # Formata diretamente para a moeda desejada
#         total_formatado = format_currency(total, "BRL", locale='pt_BR')      
#         imprime_categoria_total(categoria, total_formatado)
    
#     print("\n")  