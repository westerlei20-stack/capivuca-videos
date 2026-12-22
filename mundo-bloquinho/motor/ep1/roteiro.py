# Episódio 1 — "O TUCA VIROU PREFEITO POR 1 DIA na Cidade Bloquinho!"  (16:9, roleplay)
# (cena, personagem, fala)
FALAS = [
    ("praca", "prefeito", "Atenção, moradores da Cidade Bloquinho!"),
    ("praca", "prefeito", "Hoje eu vou sortear quem vai ser o prefeito por um dia!"),
    ("praca", "tuca", "Me escolhe! Me escolhe, senhor prefeito!"),
    ("praca", "lili", "Calma, Tuca! É sorteio, não é grito!"),
    ("sorteio", "prefeito", "E o prefeito do dia é..."),
    ("sorteio", "prefeito", "O Tuca!"),
    ("sorteio", "tuca", "Eu sou o prefeito! Eu sou o prefeito!"),
    ("gabinete", "tuca", "Primeira lei da Cidade Bloquinho:"),
    ("gabinete", "tuca", "Sorvete de graça pra todo mundo!"),
    ("gabinete", "lili", "Tuca, isso vai dar muita confusão..."),
    ("sorveteria", "lili", "Olha a fila! A cidade inteira veio!"),
    ("sorveteria", "tuca", "Ih... a máquina de sorvete vai explodir!"),
    ("sorveteria", "lili", "Eu avisei!"),
    ("limpeza", "tuca", "Segunda lei: todo mundo ajuda a limpar!"),
    ("limpeza", "lili", "Agora sim, prefeito! Isso é trabalho em equipe!"),
    ("fim", "prefeito", "E então, Tuca? O que você aprendeu hoje?"),
    ("fim", "tuca", "Que ser prefeito é cuidar de todo mundo, e não só fazer o que eu quero!"),
    ("fim", "lili", "E amanhã, quem vai ser o prefeito?"),
    ("fim", "tuca", "Se inscreve no Mundo Bloquinho pra descobrir!"),
]
VOZ = {  # id da voz Kokoro, ajuste de tom
    "tuca": (43, 1.22),
    "lili": (42, 1.12),
    "prefeito": (44, 0.97),
}
NOMES = {"tuca": "Tuca", "lili": "Lili", "prefeito": "Prefeito Bigode"}
CENAS = ["praca", "sorteio", "gabinete", "sorveteria", "limpeza", "fim"]
ANTES, DEPOIS, ENTRE = 0.8, 0.9, 0.35  # segundos de folga no começo/fim de cada cena e entre falas
FPS3D = 8
W, H = 1920, 1080
EXTRA = {"praca": 1.0, "sorteio": 2.5, "gabinete": 1.0, "sorveteria": 5.0, "limpeza": 4.0, "fim": 2.5}  # tempo de ação sem fala
