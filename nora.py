listaTemperatura = []
listaUmidade = []
listaOxigenio = []
listaPressao = []
listaRadiacao = []
listaLuz = []


def menu():
    print("\n===============================")
    print("     MENU PROJETO NORA")
    print("Cápsula Inteligente Espacial")
    print("===============================")
    print("1 - Sobre a NORA")
    print("2 - Registrar Dados da Cápsula")
    print("3 - Verificar Dados da Cápsula")
    print("4 - Medidas de Proteção")
    print("5 - Relatório Geral")
    print("6 - Simulação de Missão Espacial")
    print("0 - Sair")

    try:
        return int(input("Escolha uma opção: "))
    except ValueError:
        return -1


def sobre():
    print("\n===== SOBRE O PROJETO NORA =====\n")

    print("A NORA é uma cápsula inteligente criada para preservar")
    print("os nutrientes dos alimentos em missões espaciais de")
    print("longa duração.")
    print()
    print("O sistema monitora temperatura, umidade, oxigênio,")
    print("pressão, radiação e incidência de luz.")
    print()
    print("Seu objetivo é garantir condições ideais de")
    print("armazenamento durante toda a missão.")


def registrar_leituras():

    try:
        print("\n===== REGISTRO DOS SENSORES =====\n")

        temperatura = float(input("Temperatura (°C): "))
        umidade = int(input("Umidade (%): "))
        oxigenio = float(input("Oxigênio (%): "))
        pressao = float(input("Pressão (kPa): "))
        radiacao = float(input("Radiação (mSv): "))
        luz = input("Luz detectada (s/n): ").lower()

        listaTemperatura.append(temperatura)
        listaUmidade.append(umidade)
        listaOxigenio.append(oxigenio)
        listaPressao.append(pressao)
        listaRadiacao.append(radiacao)
        listaLuz.append(luz)

        print("\nLeitura registrada com sucesso!")

    except ValueError:
        print("\nErro: Digite valores válidos.")


def analisar_status(temperatura, umidade, oxigenio,
                    pressao, radiacao, luz):

    if radiacao >= 90:
        return "critico"

    elif (18 <= temperatura <= 22 and 30 <= umidade <= 50 and oxigenio <= 2 and 95 <= pressao <= 105 and radiacao < 70 and luz == "n"):

        return "ideal"

    else:
        return "alerta"


def statusCapsula():

    if len(listaTemperatura) == 0:
        print("\nNenhum dado cadastrado.")
        return

    temperatura = listaTemperatura[-1]
    umidade = listaUmidade[-1]
    oxigenio = listaOxigenio[-1]
    pressao = listaPressao[-1]
    radiacao = listaRadiacao[-1]
    luz = listaLuz[-1]

    status = analisar_status(
        temperatura,
        umidade,
        oxigenio,
        pressao,
        radiacao,
        luz
    )

    print("\n===== STATUS DA CÁPSULA =====\n")

    print(f"Temperatura: {temperatura} °C")
    print(f"Umidade: {umidade}%")
    print(f"Oxigênio: {oxigenio}%")
    print(f"Pressão: {pressao} kPa")
    print(f"Radiação: {radiacao} mSv")
    print(f"Luz: {luz}")

    print()

    if status == "ideal":
        print("STATUS GERAL: CONDIÇÕES IDEAIS")

    elif status == "alerta":
        print("STATUS GERAL: ALERTA")

    else:
        print("STATUS GERAL: CRÍTICO")


def medidasProtecao():

    if len(listaTemperatura) == 0:
        print("\nNenhum dado cadastrado.")
        return

    temperatura = listaTemperatura[-1]
    umidade = listaUmidade[-1]
    oxigenio = listaOxigenio[-1]
    pressao = listaPressao[-1]
    radiacao = listaRadiacao[-1]
    luz = listaLuz[-1]

    print("\n===== MEDIDAS DE PROTEÇÃO =====\n")

    houve_acao = False

    if temperatura > 22:
        houve_acao = True
        print("→ Sistema de resfriamento ativado.")

    if temperatura < 18:
        houve_acao = True
        print("→ Sistema de aquecimento ativado.")

    if umidade > 50:
        houve_acao = True
        print("→ Processo de desumidificação iniciado.")

    if oxigenio > 2:
        houve_acao = True
        print("→ Reinjeção de nitrogênio iniciada.")

    if pressao < 95:
        houve_acao = True
        print("→ Verificação de possível vazamento.")

    if luz == "s":
        houve_acao = True
        print("→ Alerta de entrada de luz.")

    if 70 <= radiacao < 90:
        houve_acao = True
        print("→ LED amarelo acionado.")

    if radiacao >= 90:
        houve_acao = True
        print("→ LED vermelho acionado.")
        print("→ Atenção imediata necessária.")

    if not houve_acao:
        print("→ LED verde acionado.")
        print("→ Sistema operando normalmente.")
        print("→ Nenhuma ação necessária.")


def relatorioGeral():

    if len(listaTemperatura) == 0:
        print("\nNenhum dado cadastrado.")
        return

    print("\n===== RELATÓRIO GERAL =====")

    for i in range(len(listaTemperatura)):

        print(f"\nLeitura {i+1}")

        print(f"Temperatura: {listaTemperatura} °C")
        print(f"Umidade: {listaUmidade} %")
        print(f"Oxigênio: {listaOxigenio} %")
        print(f"Pressão: {listaPressao} kPa")
        print(f"Radiação: {listaRadiacao} mSv")
        print(f"Luz: {listaLuz}")


def simulacao():

    if len(listaTemperatura) == 0:
        print("\nNenhum dado cadastrado.")
        return

    diasIdeal = 0
    diasAlerta = 0
    diasCritico = 0

    print("\n===== SIMULAÇÃO DA MISSÃO =====\n")

    for i in range(len(listaTemperatura)):

        status = analisar_status(
            listaTemperatura[i],
            listaUmidade[i],
            listaOxigenio[i],
            listaPressao[i],
            listaRadiacao[i],
            listaLuz[i]
        )

        if status == "ideal":
            diasIdeal += 1
            print(f"Dia {i+1} → IDEAL")

        elif status == "alerta":
            diasAlerta += 1
            print(f"Dia {i+1} → ALERTA")

        else:
            diasCritico += 1
            print(f"Dia {i+1} → CRÍTICO")

    print("\n===== RESULTADO DA MISSÃO =====")

    print(f"Dias simulados: {len(listaTemperatura)}")
    print(f"Dias ideais: {diasIdeal}")
    print(f"Dias em alerta: {diasAlerta}")
    print(f"Dias críticos: {diasCritico}")

    print()

    if diasCritico > 0:
        print("STATUS DA MISSÃO: INTERVENÇÃO NECESSÁRIA")

    elif diasAlerta > 0:
        print("STATUS DA MISSÃO: ATENÇÃO")

    else:
        print("STATUS DA MISSÃO: MISSÃO CONCLUÍDA COM SUCESSO")


while True:

    opcao = menu()

    match opcao:
        # Função 1: A primeira Funcionalidade diz a respeito do principal objetivo do projeto NORA.
        case 1:
            sobre()
        # Função 2: A segunda Funcionalidade faz um registro manual da temperatura, umidade, oxigênio, pressão, radiação e luz 
        # (porém essa funcionalidade será feita através de sensores na parte física do projeto). Elementos importantes para a 
        # preservação dos alimentos da cápsula. 
        case 2:
            registrar_leituras()
        # Função 3: A terceira Funcionalidade dita os status crítico, alerta e ideal para as condições determinadas no case 2. Para caso o alimento
        # não esteja sendo conservado corretamento devido a falha na temperatura, umidade, oxigênio, pressão, radiação ou luz ou também para o caso
        # de tudo estar ocorrendo conforme o esperado.
        case 3:
            statusCapsula()
        # Função 4: A quarta Funcionalidade é uma medida protetiva que a cápsula toma em determinado status que constar no case 3.
        case 4:
            medidasProtecao()
        # Função 5: A quinta Funcionalidade é o relatório geral de todos as leituras e todos os dados coletados pela cápsula.
        case 5:
            relatorioGeral()
        # Função Extra: Uma breve simulação de uma viagem espacial e como a NORA agiria em relação a avisos e notificações
        # além das funcionalidades acima.
        case 6:
            simulacao()

        case 0:
            print("\nEncerrando sistema...")
            break

        case _:
            print("\nOpção inválida!")

    voltar = input("\nDeseja voltar ao menu principal (s/n)? ").lower()

    if voltar != "s":
        print("\nEncerrando sistema...")
        break