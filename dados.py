from pprint import pprint
import random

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
print(type(categorias))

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
print(type(produtos_por_categoria))

# Dicionário de vendas
vendas = list()

for id in range(10):
    random_categoria = random.choice(categorias)
    random_produto = random.choice(produtos_por_categoria[random_categoria])
    print(f"{id} - Categoria: {random_categoria}, Produto: {random_produto}")
    vendas.append(
        {
            "id_venda": id,
            "categoria": random_categoria,
            "produto": random_produto,
            
        }
    )

pprint(vendas)    