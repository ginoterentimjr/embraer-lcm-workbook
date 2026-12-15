# -*- coding: utf-8 -*-
"""Conteúdo do workbook digital · Lean Change Management · Embraer (14 e 15/12/2026).
Teórico, com cases do setor e de empresas reais, e uma reflexão no fim de cada ponto."""
import json

T = {1: "#B04A1C", 2: "#4E6E8E", 3: "#2F6B6F", 4: "#B8912F", 5: "#2F6B6F", 6: "#6E4A6B", 7: "#4E6E8E", 8: "#B8912F"}


def cards(*itens):
    return '<div class="cards3">' + "".join(f"<div><b>{t}</b><p>{x}</p></div>" for t, x in itens) + "</div>"


def case(setor, empresa, titulo, corpo, licao, fonte):
    return {"t": "case", "setor": setor, "empresa": empresa, "titulo": titulo, "html": corpo, "licao": licao, "fonte": fonte}


def reflexao(k, perguntas=None, associar=None, titulo="Para firmar o conceito"):
    campos = []
    for i, (rot, ph) in enumerate(perguntas or []):
        campos.append({"k": f"{k}.r{i + 1}", "rotulo": rot, "tipo": "area", "ph": ph, "linhas": 3})
    if associar:
        campos.append(dict(associar, k=f"{k}.as", tipo="associar"))
    return {"t": "reflexao", "titulo": titulo, "campos": campos}


B1 = {
    "id": "b1", "num": "01", "nome": "O que é gestão de mudanças", "tom": T[1],
    "titulo": "Gestão de mudanças: <em>do sistema no ar ao benefício</em>",
    "pergunta": "O que, exatamente, gerimos quando gerimos uma mudança?",
    "constroi": "Uma linguagem comum sobre mudança",
    "capaz": ["Explicar, com as próprias palavras, o que é gestão de mudanças e onde ela se aplica.",
              "Distinguir entrega, capacidade em uso e benefício numa mudança real.",
              "Identificar o que muda na organização, nos times e nos indivíduos."],
    "itens": [
        {"t": "conceito", "titulo": "Mudança é uma diferença que se observa",
         "html": "<p>Van de Ven e Poole definem mudança como <b>a observação empírica de uma diferença na forma, na qualidade ou no estado de uma entidade organizacional ao longo do tempo</b>. Duas consequências práticas. A primeira: se ninguém consegue observar a diferença, a mudança ainda não aconteceu, por mais que o projeto tenha terminado. A segunda: toda mudança é a passagem de um estado a outro, e o trabalho de quem a conduz está no caminho entre os dois.</p>"
                 "<p>A ACMP completa a ideia com a definição de referência da profissão: gestão de mudanças é <b>a prática de aplicar uma abordagem estruturada para conduzir a transição de uma organização de um estado atual para um estado futuro, a fim de alcançar os benefícios esperados</b>.</p>",
         "fonte": "Van de Ven, A. H.; Poole, M. S. (1995). Explaining development and change in organizations. Academy of Management Review, 20(3). ACMP (2014). The Standard for Change Management."},
        {"t": "conceito", "titulo": "Três gestões, três resultados",
         "html": cards(("Gestão de projetos · entregas", "A solução pronta, testada e disponível, no prazo e no orçamento. A liberação acontece num dia."),
                       ("Gestão da mudança · capacidades em uso", "Pessoas trabalhando do novo jeito, sem caminhos paralelos. A adoção exige semanas e meses."),
                       ("Gestão de portfólio · benefícios", "O resultado que justificou a decisão. Só se mede depois que a capacidade está em uso."))
                 + "<p>Quem mede apenas a entrega comemora a liberação e não percebe que o uso caiu na terceira semana. A capacidade em uso é a ponte entre a entrega e o benefício, e é exatamente ela que a equipe de mudança constrói.</p>",
         "fonte": "Material de referência do curso Lean Change Agent (leanchange.org)."},
        case("Indústria de alimentos · ERP", "Hershey, 1999", "A entrega no ar, a capacidade fora de uso",
             "<p>Em julho de 1999, a Hershey ligou de uma só vez um novo conjunto de sistemas de gestão, planejamento e relacionamento com clientes, um projeto de cerca de US$ 112 milhões. Para cumprir o cronograma antes da temporada de Halloween, etapas de teste foram encurtadas. O sistema entrou no ar, mas os pedidos não fluíam: a empresa deixou de entregar cerca de US$ 100 milhões em pedidos naquele Halloween, mesmo com estoque nos armazéns, e as ações caíram 8%.</p>"
             "<p>Do ponto de vista do projeto, houve entrega. Do ponto de vista da mudança, faltou a capacidade em uso: pessoas, processos e dados prontos para operar o novo jeito no momento de maior demanda.</p>",
             "Uma data de virada fixa exige que a prontidão das pessoas seja medida com o mesmo rigor que os testes do sistema.",
             "Computerworld (2009), 10 famous ERP disasters; CIO.com, Hershey's bittersweet lesson."),
        case("Aeroespacial · serviços", "Rolls-Royce, desde 1962", "Pagar pelo benefício, não pela entrega",
             "<p>Em 1962, a Rolls-Royce criou o Power-by-the-Hour para o motor Viper: o operador passou a pagar um valor fixo por hora de voo, e não pela peça entregue. O modelo alinhou os interesses do fabricante e do operador, que só paga pelos motores que funcionam. Ele é a base do TotalCare, apoiado pelo monitoramento da saúde dos motores em operação.</p>"
             "<p>A lógica serve de metáfora para a gestão de mudanças: o valor está na hora voada, isto é, na capacidade em uso, e não no motor entregue.</p>",
             "Quando o indicador é a hora voada, a atenção se volta para o uso. O mesmo vale para uma ferramenta liberada às áreas.",
             "Rolls-Royce (2012). Rolls-Royce celebrates 50th anniversary of Power-by-the-Hour; Rolls-Royce, TotalCare."),
        reflexao("e1.b1", [("Numa mudança que você acompanha hoje, o que já foi entregue e o que ainda não está em uso?", "A entrega é… O que ainda não está em uso é…"),
                           ("Que indicador mostraria a capacidade em uso dessa mudança, como a hora voada mostra o motor funcionando?", "Por exemplo: uso semanal por pessoa da área")],
                 {"rotulo": "Associe cada resultado à gestão que responde por ele", "opcoes": ["Projetos", "Mudança", "Portfólio"],
                  "pares": [["Sistema liberado no prazo e no orçamento", "Projetos"], ["Áreas trabalhando do novo jeito, sem planilha paralela", "Mudança"],
                            ["Redução do tempo de fechamento que justificou o investimento", "Portfólio"], ["Uso semanal da ferramenta por pessoa da área", "Mudança"]]}),
    ]}

B2 = {
    "id": "b2", "num": "02", "nome": "Duas abordagens", "tom": T[2],
    "titulo": "Resolver o problema <em>e adotar a mudança</em>",
    "pergunta": "Quanta adoção a mudança pede, e que abordagem isso exige?",
    "constroi": "A lente para escolher a abordagem",
    "capaz": ["Classificar uma iniciativa como problema conhecido, conhecível ou incognoscível.",
              "Distinguir o PDCA do DCAP e reconhecer quando usar cada um.",
              "Diferenciar resolver o problema de conduzir a adoção."],
    "itens": [
        {"t": "conceito", "titulo": "Do racionalismo ao preditivo, do empirismo ao ágil",
         "html": cards(("Preditivo · PDCA", "O conhecimento existe antes da execução. Planejar, fazer, checar e agir: o plano vem primeiro. Funciona para problemas conhecidos."),
                       ("Ágil · DCAP", "O conhecimento vem da experiência. Fazer em pequena escala, checar, agir e só então planejar o próximo ciclo. Funciona para o conhecível."),
                       ("Foresight", "Quando nem a experiência responde a tempo: acompanhar sinais fracos e construir cenários. É o terreno do incognoscível."))
                 + "<p>Uma mesma iniciativa combina abordagens. A virada técnica de um sistema costuma ser um problema conhecido, com roteiro e testes. A adoção pelas áreas é conhecível: o que faz as pessoas usarem só se descobre com hipóteses e experimentos.</p>",
         "fonte": "Guia do Scrum (2020). Snowden, D.; Boone, M. (2007). A leader's framework for decision making. Harvard Business Review."},
        {"t": "conceito", "titulo": "Quanta adoção a mudança pede?",
         "html": "<p>Nem toda mudança pede adoção. Trocar as rodinhas das cadeiras de um andar é um bom exemplo: no dia seguinte, as pessoas chegam e sentam, sem precisar querer nem aprender nada. Um plano bem executado resolve. Trocar um sistema que as áreas usam há anos é o oposto: a solução técnica pode estar pronta, e ainda assim a mudança não aconteceu. Hábitos de anos mudam por difusão, e a difusão pede experimentos, tentativas e aprendizado com o sistema e com as pessoas.</p>"
                 "<p>No filme Fome de Poder, os irmãos McDonald resolvem a cozinha de forma ágil, desenhando com giz numa quadra de tênis e redesenhando até o fluxo funcionar, e tratam a mudança das pessoas de forma preditiva, como um plano a cumprir.</p>",
         "fonte": "Rogers, E. M. (2003). Diffusion of Innovations, 5ª ed. Free Press. Fome de Poder (The Founder), John Lee Hancock, 2016."},
        case("Varejo · ERP", "Lidl, 2011 a 2018", "Dobrar o sistema para não mudar o processo",
             "<p>Em 2011, a Lidl iniciou o eLWIS, a substituição do seu sistema próprio de gestão de mercadorias por uma solução SAP para varejo. Um ponto de atrito apareceu cedo: a Lidl valorizava o estoque pelo preço de compra, enquanto o padrão do software trabalhava com o preço de venda. Em vez de mudar o processo, a empresa adaptou o sistema. Depois de sete anos e pilotos em poucos países, a direção encerrou o projeto em 2018, informando que os objetivos não seriam alcançados com esforço razoável; a imprensa especializada estimou o gasto em cerca de € 500 milhões.</p>",
             "Em migrações para sistemas padrão, a pergunta de adoção chega antes da técnica: que processo as áreas estão dispostas a mudar?",
             "Computerwoche (2018), Lidl stoppt millionenschweres SAP-Projekt; Consultancy.uk (2018)."),
        reflexao("e1.b2", [("Numa mudança da sua ilha, que parte é conhecida e pede plano, e que parte pede adoção e ciclos curtos?", "Conhecido: … Pede adoção: …"),
                           ("O que a sua área estaria disposta a mudar no processo para não adaptar o sistema?", "")],
                 {"rotulo": "Associe cada iniciativa à abordagem", "opcoes": ["Preditiva", "Ágil", "Foresight"],
                  "pares": [["Trocar as impressoras por modelos que se operam do mesmo jeito", "Preditiva"],
                            ["Substituir uma planilha usada há dez anos por um painel no novo sistema", "Ágil"],
                            ["Fazer as equipes de engenharia usarem um assistente de IA que não pediram", "Ágil"],
                            ["Antecipar como a IA vai transformar o trabalho no setor aeroespacial até 2035", "Foresight"]]}),
    ]}

B3 = {
    "id": "b3", "num": "03", "nome": "Por onde começar", "tom": T[3],
    "titulo": "O motor: <em>insights, opções e experimentos</em>",
    "pergunta": "Por onde começa uma mudança quando ninguém sabe ainda o caminho?",
    "constroi": "O primeiro ciclo do motor e o modelo do sucesso",
    "capaz": ["Situar o motor no Lean Change Operating System.",
              "Separar insights de opções, sem pular etapas.",
              "Descrever o sucesso de uma mudança de forma que todos reconheçam."],
    "itens": [
        {"t": "conceito", "titulo": "O motor Lean Change",
         "html": cards(("Insights", "O que se descobre sobre a situação: conversas, dados, observação. Ainda sem solução."),
                       ("Opções", "Caminhos possíveis, cada um com o seu compromisso: o que custa e o que entrega."),
                       ("Experimentos", "A opção escolhida, testada em escala controlada: preparar, introduzir e revisar."))
                 + "<p>O erro mais comum é começar pela solução. O motor obriga a ordem: primeiro entender, depois escolher entre opções e, por fim, testar. A revisão de cada experimento gera novos insights, e o ciclo recomeça.</p>",
         "fonte": "Little, J. (2014). Lean Change Management. Happy Melly Express."},
        case("Aeroespacial · dados", "Airbus Skywise, 2015 a 2018", "Começar por um problema real e crescer em ciclos",
             "<p>A plataforma de dados Skywise nasceu de um problema concreto: o aumento da cadência de produção do A350, por volta de 2015, que exigia enxergar gargalos em toda a cadeia de fornecimento. Com a Palantir, a Airbus integrou dados de várias fontes num modelo único e usou o primeiro caso para acelerar a produção. Só depois, em 2017, abriu a plataforma às companhias aéreas no Salão de Le Bourget, e em 2018 estendeu-a aos fornecedores.</p>"
             "<p>A sequência é a do motor: um insight sobre um problema real, uma opção testada em escala controlada e a expansão a partir do que funcionou.</p>",
             "Uma rede de dados e IA cresce melhor a partir de um caso de uso que a área sente, e não a partir da plataforma.",
             "Airbus (2017), Airbus launches Skywise; Airbus (2018), Airbus extends Skywise to suppliers; CIO.com, Airbus CIO plan to disrupt aviation with data."),
        reflexao("e1.b3", [("Que insight a sua ilha ainda não tem sobre a mudança e que mudaria as opções?", ""),
                           ("Qual seria o equivalente, na sua mudança, ao primeiro caso do A350: um problema pequeno, real e sentido pela área?", "")]),
    ]}

B4 = {
    "id": "b4", "num": "04", "nome": "Alinhamento", "tom": T[4],
    "titulo": "Tela da Mudança <em>e perspectivas</em>",
    "pergunta": "Como alinhar uma mudança sem tentar convencer ninguém?",
    "constroi": "A Tela da Mudança e a paisagem da ilha",
    "capaz": ["Explicar para que serve a Tela da Mudança e quando ela entra.",
              "Mapear as perspectivas de quem vive a mudança.",
              "Identificar as forças que apoiam e as que bloqueiam a adoção."],
    "itens": [
        {"t": "conceito", "titulo": "Contact, Bearing e Navigate",
         "html": cards(("Contact", "Entender o problema e quem vive a mudança."),
                       ("Bearing", "Definir a direção com quem vai caminhar junto. É aqui que entra a Tela da Mudança."),
                       ("Navigate", "Experimentar e ajustar em ciclos curtos."))
                 + "<p>A Tela da Mudança é uma conversa numa página só. A ilha escolhe até nove campos, os que a próxima conversa com as áreas precisa responder, e deixa ao lado, como decisão consciente, o que ficou de fora. Ela é revisada a cada ciclo com o que os experimentos ensinaram.</p>"
                 "<p>José Saramago dizia que o ato de convencer é uma falta de respeito, uma tentativa de colonizar o outro. A tela propõe o caminho inverso: em vez de convencer, construir junto.</p>",
         "fonte": "Little, J. (2014). Lean Change Management. Happy Melly Express."},
        {"t": "conceito", "titulo": "Perspectivas e campo de forças",
         "html": "<p>Uma mesma mudança é vista de formas diferentes em cada camada. A diretoria olha para o resultado da organização; os gestores, para a sua área e a sua equipe; os usuários, para o que muda no dia seguinte. Todas são legítimas. Kurt Lewin mostrou que toda situação se mantém em equilíbrio entre forças que empurram para a mudança e forças que a seguram: reduzir uma força de bloqueio costuma valer mais que aumentar a pressão.</p>",
         "fonte": "Lewin, K. (1951). Field Theory in Social Science. Harper."},
        case("Indústria · produtos digitais", "GE Digital e Predix, 2015 a 2022", "Uma plataforma que as próprias áreas não adotaram",
             "<p>Em 2015, a GE criou a GE Digital para transformar o Predix na plataforma de internet industrial da companhia, com a ambição de grandes receitas de software. A plataforma foi construída de forma centralizada e oferecida às unidades de negócio, como aviação e energia. Analistas registraram que a GE não conseguiu persuadir as próprias divisões industriais a adotar o Predix, e a centralização afastou o software do equipamento que ele deveria servir. Em 2022, o nome Predix foi retirado e parte da tecnologia passou a compor outra linha de produtos.</p>",
             "Um produto digital interno precisa da perspectiva de quem vai usá-lo desde a primeira conversa, e não apenas no lançamento.",
             "TechTarget, Predix platform may benefit from GE Digital spinoff; Harvard Digital Initiative, GE Digital: One Size Fits None."),
        reflexao("e1.b4", [("Na paisagem da sua ilha, qual perspectiva ainda não foi ouvida, e o que ela diria sobre a mudança?", ""),
                           ("Qual força de bloqueio, se reduzida, liberaria a adoção mais do que qualquer pressão adicional?", "")]),
    ]}

B5 = {
    "id": "b5", "num": "05", "nome": "O motor completo", "tom": T[5],
    "titulo": "Insights, opções <em>e experimentos</em>",
    "pergunta": "Como sair do que sabemos para um experimento que ensina?",
    "constroi": "A paisagem com os campeões, as opções mais promissoras a partir das cartas e dois experimentos com medidas",
    "capaz": ["Identificar insights com a paisagem em LEGO e o campo de forças.",
              "Gerar e escolher as opções mais promissoras a partir da carta mais votada e do modelo do sucesso.",
              "Formular experimentos com hipótese, medida de resultado, medida de aprendizado e linha de base."],
    "itens": [
        {"t": "conceito", "titulo": "A tríade do motor, passo a passo",
         "html": cards(("1 · Insights", "O que sabemos? O que precisamos saber? Que suposições temos? Hoje: a rede de campeões em LEGO, na curva de Rogers, e o campo de forças por camada."),
                       ("2 · Opções", "O que poderíamos fazer, e que compromisso cada opção exige? Hoje: as cartas do jogo, a carta mais votada da ilha, a conversa diante do modelo do sucesso e até duas opções mais promissoras."),
                       ("3 · Experimentos", "Qual é a hipótese, quais são as medidas, por quanto tempo testar? Hoje: a emergência na paisagem, o cartão de experimento e a revisão por outra ilha."))
                 + "<p>Começar pelos insights é o antídoto da pressa: quem pula direto para a solução, ou pede a resposta à IA antes de entender o caso, pula a primeira estação do motor. Toda opção diz o compromisso que exige, e toda opção escolhida se transforma em experimento. Na revisão, uma decisão: pivotar, prosseguir ou pausar.</p>",
         "fonte": "Little, J. (2014). Lean Change Management. Happy Melly Express."},
        {"t": "conceito", "titulo": "O jogo das cartas: como acessar e o que fazer",
         "html": "<p><b>Acesso.</b> No celular, pelo QR code do slide ou pelo endereço <b>link.ginoterentim.com/embraer-cartas</b>. Se a rede corporativa não abrir o endereço, use o celular fora do wi-fi. Na primeira tela, digite o nome da mudança da sua ilha.</p>"
                 + cards(("1 · Em silêncio", "Marque até cinco cartas, tocando nelas. A pergunta que orienta a escolha: que pergunta mais chamou a sua atenção, porque precisa ser respondida para a mudança ter sucesso? A cor não importa."),
                         ("2 · Ver Marcadas", "No alto da tela, toque em Ver Marcadas e, dentro dele, em Salvar como PDF, para ficar com o arquivo."),
                         ("3 · Na ilha", "Cada pessoa diz só o número e a cor das cartas; o escriba conta por cor, as repetidas, e aponta a carta mais votada."))
                 + "<p>São 34 cartas do Change Management Game, da Management 3.0, em quatro cores: Ambiente (1 a 8), Pessoas (9 a 18), Rede (19 a 27) e Sistema (28 a 34). Depois, diante do modelo do sucesso, a ilha conversa: como a carta mais votada ajuda o modelo a acontecer na mudança? Cada pessoa escreve uma opção num post-it, com o compromisso que exige, e a ilha marca com estrela até duas opções mais promissoras, que seguem para os experimentos.</p>",
         "fonte": "Appelo, J. Change Management Game, Management 3.0."},
        {"t": "conceito", "titulo": "Métricas de experimentação",
         "html": cards(("Medida de resultado", "Vem dos critérios de sucesso da ilha. Exemplo, apenas ilustrativo: o uso semanal do assistente de 25% para 60%."),
                       ("Medida de aprendizado", "Aparece antes do resultado e avisa cedo se o caminho está certo. Exemplo: as dúvidas recorrentes caindo pela metade."),
                       ("Linha de base", "Medida na semana zero, antes de começar. Sem ela, ninguém sabe se houve mudança."))
                 + "<p>Toda medida de experimento tem linha de base, alvo e prazo. Quando o experimento envolve equipes diferentes, a comparação só é justa com a mesma medida, a mesma linha de base e o mesmo prazo para todas. O modelo de redação do cartão: <b>achamos que, se implementarmos esta opção, nós iremos resolver este problema, o que contribui para este comportamento que queremos obter, e saberemos que funciona quando observarmos estas medidas</b>. A mudança viável mínima mantém o risco controlado: um processo, uma localidade, uma equipe, de duas a seis semanas, reversível.</p>",
         "fonte": "Little, J. (2014). Lean Change Management. Happy Melly Express; material oficial do curso Lean Change Agent (leanchange.org)."},
        {"t": "conceito", "titulo": "O que as ilhas trouxeram no Dia 1",
         "html": cards(("ELEVATE", "Parte do fechamento ainda é feita manualmente; a distância entre quem produz o número e quem decide com ele; o tempo entre o dado disponível e a decisão como métrica."),
                       ("Adoção de IA", "Perfis diferentes, da gerência à área administrativa, com barreiras diferentes; uso responsável e confidencialidade numa empresa de defesa; nem todo grupo tem um benefício claro."),
                       ("Produtos Digitais", "Produtos digitais ou eficiência?; muitas áreas sem dados de eficiência, e, sem linha de base, a mudança fica na retórica; a área de produtos chega como oportunidade, e não como território."))
                 + "<p>Esses pontos são insumo para os insights, as opções e os experimentos de hoje. Uma pergunta por ilha, para começar: <b>e se uma etapa manual do fechamento fosse substituída numa só área, em quatro semanas?</b> <b>E se cada perfil começasse por uma tarefa real e permitida?</b> <b>E se a área medisse a eficiência do próprio processo antes de receber o produto?</b></p>",
         "fonte": "Contribuições da turma no Dia 1, sem identificação de pessoas."},
        case("Serviços financeiros · IA", "Morgan Stanley, 2023 a 2024", "Testar cada uso antes de liberar",
             "<p>Ao implantar um assistente de IA generativa aos assessores financeiros, a Morgan Stanley adotou uma disciplina: cada caso de uso passa por avaliações com especialistas antes de ser liberado, começando por resumos e evoluindo para outros usos à medida que a equipe aprendia. O resultado relatado pela empresa é a adoção do assistente por mais de 98% das equipes de assessores.</p>",
             "Na adoção de IA, a confiança vem de testes visíveis e de critérios de qualidade definidos com quem usa.",
             "OpenAI, Morgan Stanley uses AI evals to shape the future of financial services; Morgan Stanley (2024), AI @ Morgan Stanley Debrief launch."),
        reflexao("e2.b5", [("Escreva o experimento da sua ilha: achamos que, se…, nós iremos…, o que contribui para…, e saberemos que funciona quando…", "Achamos que, se…"),
                           ("Qual é a medida de resultado, qual é a medida de aprendizado e qual é a linha de base?", "Resultado: … Aprendizado: … Linha de base: …")]),
    ]}

B6 = {
    "id": "b6", "num": "06", "nome": "Lentes e campeões", "tom": T[6],
    "titulo": "Rogers, Satir, ADKAR <em>e a rede de campeões</em>",
    "pergunta": "O que a reação das pessoas está dizendo sobre a mudança?",
    "constroi": "Uma leitura por nível e a rede de campeões da ilha",
    "capaz": ["Ler as respostas à mudança sem o rótulo de resistência.",
              "Usar as lentes de cada nível: o 7S na organização, Rogers nos times, Satir e ADKAR nas pessoas.",
              "Identificar os campeões que aproximam da mudança quem ainda está longe."],
    "itens": [
        {"t": "conceito", "titulo": "O centro de conceitos",
         "html": "<p>As três estações do centro de conceitos, com correção automática, ficam em <b><a href=\"centros.html\">link.ginoterentim.com/embraer-centros</a></b>: Rogers nos times, Satir e ADKAR nas pessoas; na organização, a lente é o 7S do Dia 1. Oito minutos por estação, um post-it da ilha em cada folha antes do sino.</p>",
         "fonte": "Rogers, E. M. (2003). Diffusion of Innovations. 5. ed. Free Press. Satir, V. et al. (1991). The Satir Model. Hiatt, J. (2006). ADKAR. Prosci."},
        {"t": "conceito", "titulo": "As lentes de cada nível",
         "html": cards(("Organização · 7S", "Estratégia, estrutura e sistemas são os elementos rígidos; estilo, pessoas e habilidades, os flexíveis; os valores compartilhados ficam no centro. A mudança se sustenta quando os sete se alinham."),
                       ("Times · Rogers", "A adoção se espalha por grupos: inovadores, adotantes iniciais, maioria inicial, maioria tardia e retardatários. Cada grupo pede um argumento diferente, e a passagem dos adotantes iniciais para a maioria é onde muitas adoções estagnam."),
                       ("Indivíduos · Satir", "Um elemento estranho desorganiza o status quo; segue-se um período de caos antes da ideia transformadora, da integração e do novo status quo."),
                       ("Indivíduos · ADKAR", "Consciência, desejo, conhecimento, habilidade e reforço. Quando um elemento falta, a reação muda: confusão, resistência, ansiedade, frustração ou regressão."))
                 + "<p>Resistência é um rótulo que esconde a informação. Uma reação costuma dizer que falta o porquê, o querer, o saber, o conseguir ou o que sustenta o novo jeito.</p>",
         "fonte": "Waterman, R. H.; Peters, T. J.; Phillips, J. R. (1980). Structure is not organization. Business Horizons, 23(3). Rogers, E. M. (2003). Diffusion of Innovations. Satir, V. et al. (1991). The Satir Model. Hiatt, J. (2006). ADKAR. Prosci."},
        {"t": "conceito", "titulo": "A rede de campeões",
         "html": "<p>Rogers mostra que a adoção avança pelos líderes de opinião, concentrados entre os adotantes iniciais: a maioria adota quando vê colegas respeitados usando. Nas organizações, ele chama de <b>campeão</b> quem coloca o próprio peso a favor da inovação e vence a indiferença e a resistência. Na paisagem em LEGO, a ilha posiciona os atores na curva, em volta do modelo do sucesso, e escolhe os campeões: quem, perto do sucesso, aproxima quem ainda está longe. Os campeões de hoje de manhã voltam à tarde, na rede de agentes de mudança da equipe.</p>",
         "fonte": "Rogers, E. M. (2003). Diffusion of Innovations. 5. ed. Free Press, capítulos 8 e 10."},
        case("Saúde pública · difusão", "Los Molinas, Peru", "Uma boa ideia que não se difundiu",
             "<p>Everett Rogers abre o seu livro clássico com o caso de uma vila no Peru em que uma agente de saúde trabalhou por dois anos para convencer as famílias a ferver a água de beber. A prática era simples e salvaria vidas, e ainda assim poucas famílias a adotaram: ferver a água contrariava crenças locais sobre alimentos quentes e frios, e a agente se apoiou em quem tinha pouca influência na comunidade.</p>",
             "A difusão depende de quem adota primeiro e de como a mudança conversa com as crenças de cada grupo.",
             "Rogers, E. M. (2003). Diffusion of Innovations, 5ª ed., capítulo 1."),
        case("Biotecnologia · IA", "Moderna, 2023 a 2024", "Uma rede interna de campeões",
             "<p>Para estender a IA generativa a toda a empresa, a Moderna combinou três frentes: treinamentos e escuta individual, um concurso de prompts que revelou cerca de cem usuários avançados, organizados como uma rede interna de campeões, e o envolvimento do presidente e do comitê executivo. Dois meses depois de adotar o ChatGPT Enterprise, a empresa contava 750 GPTs criados pelas áreas.</p>",
             "A capacitação ganha escala quando quem aprende primeiro passa a ensinar os colegas. Para aprofundar a capacitação que permanece, volte à página 12 da apostila, marcada com asterisco.",
             "OpenAI, Moderna case study."),
        reflexao("e2.b6", [("Pense numa reação forte que você já ouviu sobre uma mudança. Que informação ela trazia: porquê, querer, saber, conseguir ou sustentar?", ""),
                           ("Quem são os campeões da mudança da sua ilha, e o que os faria ensinar os colegas?", "")],
                 {"rotulo": "Associe cada lente ao nível em que ela ajuda mais", "opcoes": ["Organização", "Times", "Indivíduos"],
                  "pares": [["Sete elementos (7S)", "Organização"], ["Difusão de Rogers", "Times"], ["Curva de Satir", "Indivíduos"], ["ADKAR", "Indivíduos"]]}),
    ]}

B7 = {
    "id": "b7", "num": "07", "nome": "O framework da equipe", "tom": T[7],
    "titulo": "A Tela da Mudança <em>e o framework da equipe</em>",
    "pergunta": "Que estrutura sustenta a mudança quando a formação acabar?",
    "constroi": "A Tela da Mudança da ilha, princípios guia e a estrutura em quatro frentes",
    "capaz": ["Escolher os campos da Tela da Mudança que a mudança da ilha precisa responder agora.",
              "Desenhar a estrutura mínima viável da equipe: rede de agentes, papéis, sustentação e cadência.",
              "Formular princípios guia simples."],
    "itens": [
        {"t": "conceito", "titulo": "A Tela da Mudança",
         "html": "<p>A Tela da Mudança é uma conversa numa página só: até nove campos, escolhidos pela ilha entre dezoito cartões e dois em branco, com o que a próxima conversa com as áreas precisa responder. O que fica de fora segue ao lado da tela, como decisão consciente, e volta na revisão. O conteúdo de referência está no Dia 1, bloco 4: Contact, Bearing e Navigate, perspectivas e campo de forças.</p>",
         "fonte": "Little, J. (2014). Lean Change Management. Happy Melly Express."},
        {"t": "conceito", "titulo": "Rede de agentes e princípios guia",
         "html": "<p>Uma equipe pequena não alcança uma organização inteira sozinha. A rede de agentes de mudança conduz a conversa para dentro das áreas: pessoas respeitadas pelos colegas, com tempo reconhecido e um canal direto com a equipe. Ela começa pelos campeões que as ilhas construíram de manhã. Os princípios guia simples orientam as decisões quando ninguém está olhando. Um bom princípio cabe numa frase, começa por um verbo e explicita a escolha e a renúncia.</p>"
                 + cards(("Patrocínio", "Dá direção e remove obstáculos."), ("Equipe de mudança", "Desenha, mede e aprende com os experimentos."), ("Rede de agentes", "Conduz a conversa dentro das áreas.")),
         "fonte": "Little, J. (2014). Lean Change Management. Happy Melly Express; material oficial do curso Lean Change Agent (leanchange.org)."},
        reflexao("e2.b7", [("Escreva um princípio guia para a equipe, com a escolha e a renúncia.", "Testar com quem vive a mudança antes de escalar. Escolha: … Renúncia: …"),
                           ("Que papel da rede de agentes faz mais falta hoje na mudança que você acompanha?", "")]),
    ]}

B8 = {
    "id": "b8", "num": "08", "nome": "Critérios de sucesso", "tom": T[8],
    "titulo": "Critérios de sucesso <em>a partir do modelo</em>",
    "pergunta": "Como saber, em um ou dois meses, que a mudança funcionou?",
    "constroi": "Critérios com indicador, linha de base e faixas de tolerância",
    "capaz": ["Definir critérios de sucesso com indicador, linha de base e faixas de tolerância.",
              "Relacionar os critérios às seis dimensões da turma.",
              "Construir os critérios a partir do modelo compartilhado do sucesso."],
    "itens": [
        {"t": "conceito", "titulo": "Seis dimensões e o método objetivo, sinal e métrica",
         "html": cards(("Adoção", "Quantas pessoas usam o novo jeito."), ("Engajamento das áreas", "Quanto as áreas participam e propõem."), ("Equipe do produto", "Quanto o time do produto aprende com o uso."),
                       ("Capacitação", "Quanto as pessoas sabem e conseguem fazer."), ("Uniformidade", "Quanto o uso é consistente entre áreas."), ("Autonomia", "Quanto as áreas seguem sem apoio constante."))
                 + "<p>No Google, Kerry Rodden, Hilary Hutchinson e Xin Fu propuseram o HEART: felicidade, engajamento, adoção, retenção e sucesso na tarefa. O ponto mais útil do método é a sequência <b>objetivo, sinal e métrica</b>: primeiro o que se quer, depois o comportamento que mostra que está acontecendo e, só então, o número. Cada critério ganha faixas de tolerância: insucesso, atenção e sucesso, e cada faixa diz o que a equipe faz se o número cair nela. Os critérios de hoje cedo são a medida de resultado dos experimentos da manhã.</p>",
         "fonte": "Rodden, K.; Hutchinson, H.; Fu, X. (2010). Measuring the user experience on a large scale. CHI 2010."},
        reflexao("e2.b8", [("Para uma das seis dimensões, escreva o objetivo, o sinal e a métrica.", "Objetivo: … Sinal: … Métrica: …"),
                           ("Que critério da sua ilha serve de medida de resultado para um experimento?", "")]),
    ]}

DOC = {
    "caminho": [[1, "Dia 1 · Base e alinhamento", "14/12 · presencial", T[1], "Gestão de mudanças, duas abordagens, o motor e a Tela da Mudança", "Dia 1"],
                [2, "Dia 2 · Prática e framework", "15/12 · presencial", T[5], "Critérios, lentes e campeões, o motor completo em LEGO, a Tela e o framework", "Dia 2"]],
    "encontros": [
        {"n": 1, "tom": T[1], "data": "14 de dezembro de 2026", "titulo": "Base <em>e alinhamento</em>",
         "lede": "O que é gestão de mudanças, a diferença entre resolver o problema e conduzir a adoção, por onde começa o Lean Change e como alinhar a mudança com quem vai vivê-la.",
         "capaz": ["Explicar o que é gestão de mudanças e distinguir entrega, capacidade em uso e benefício.",
                   "Escolher a abordagem a partir do tipo de problema e da adoção que a mudança pede.",
                   "Usar o motor Lean Change e a Tela da Mudança na mudança da sua ilha."],
         "blocos": [B1, B2, B3, B4]},
        {"n": 2, "tom": T[5], "data": "15 de dezembro de 2026", "titulo": "Prática <em>e framework</em>",
         "lede": "Critérios de sucesso a partir do modelo, as lentes de Rogers, Satir e ADKAR com a rede de campeões, o motor completo em LEGO, com insights, opções e experimentos, a Tela da Mudança e o framework da equipe.",
         "capaz": ["Definir critérios de sucesso com indicador, linha de base e faixas.",
                   "Conduzir o motor completo, com insights, opções e experimentos com medidas.",
                   "Desenhar a Tela da Mudança da ilha, a estrutura da equipe e os princípios guia."],
         "blocos": [B8, B6, B5, B7]},
    ]}

json.dump(DOC, open("conteudo.json", "w"), ensure_ascii=False, indent=1)
print("ok", sum(len(b["itens"]) for e in DOC["encontros"] for b in e["blocos"]), "itens")
