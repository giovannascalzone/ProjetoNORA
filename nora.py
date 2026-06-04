listaTemperatura = []
listaUmidade = []
listaOxigenio = []
listaPressao = []
listaLuz= []
listaRadiacao = []

def menu():
    print()
    print("===============================")
    print("     MENU PROJETO NORA")
    print("Cápsula Inteligente Espacial")
    print("===============================")
    print("1 - Sobre a NORA")
    print("2 - Registrar Dados da Cápsula")
    print("3 - Verificar Dados da Cápsula")
    print("4 - Medida de proteção da NORA")
    print("5 - Relatório Geral")
    print("6 - Simulação de Missão Espacial")
    print("0 - Sair")
    opcao = int(input("Escolha uma opção: "))
    return opcao

def sobre():
    print()
    print("                              ===== SOBRE O PROJETO NORA =====")
    print()
    print("     A NORA é uma cápsula inteligente criada para preservar os nutrientes dos alimentos")
    print("     em missões espaciais de longa duração. O sistema monitora temperatura, umidade,")
    print("     oxigênio, pressão e luz, garantindo condições ideais de armazenamento. Com proteção")
    print("     contra radiação e controle automatizado do ambiente, a NORA aumenta a segurança")
    print("     alimentar dos astronautas durante viagens espaciais.")

def registrar_leituras():
    print()
    try:
        print("===== REGISTRO DE LEITURA DOS SENSORES =====")
        print()
        print("Informe os dados coletados pela cápsula NORA:")
        temperatura = float(input("Temperatura(°C): "))
        listaTemperatura.append(temperatura)
        umidade = int(input("Umidade(%): "))
        listaUmidade.append(umidade)
        oxigenio = int(input("Oxigênio(%): "))
        listaOxigenio.append(oxigenio)
        pressao = float(input("Pressão(kPa): "))
        listaPressao.append(pressao)
        radiacao = float(input("Radição(mSv): "))
        listaRadiacao.append(radiacao)
        luz = input("Luzes detectadas(s/n)? ").lower()
        listaLuz.append(luz)
        return temperatura, umidade, oxigenio, pressao, luz, radiacao
    except(ValueError):
        print("Valor Inválido!")

def relatorioGeral():
    print()
    if len(listaTemperatura) == 0:
        print("Nenhum dado cadastrado. Por favor cadastre os dados da cápsula!")
        return
    print()
    print(" ===== REGISTRO DE DADOS DA CÁPSULA =====")
    for i in range(len(listaTemperatura)):
        print(f"\nLeitura {i+1}")
        print(f"Temperatura: {listaTemperatura} °C")
        print(f"Umidade: {listaUmidade}%")
        print(f"Oxigênio: {listaOxigenio}%")
        print(f"Pressão: {listaPressao} kPa")
        print(f"Radiação: {listaRadiacao} mSv")
        print(f"Luz: {listaLuz}")

def statusCapsula():
    if len(listaTemperatura) == 0:
        print("Nenhuma Dado cadastrada. Por favor cadastre os dados da cápsula!")
    else:
        temperatura = listaTemperatura[-1]
        umidade = listaUmidade[-1]
        oxigenio = listaOxigenio[-1]
        pressao = listaPressao[-1]
        luz = listaLuz[-1]
        radiacao = listaRadiacao[-1]

        if temperatura < 18 or umidade < 30 or oxigenio > 2 or pressao < 95 or radiacao >= 70 and radiacao < 90 or luz == 's':
            print("====== STATUS DA CÁPSULA NORA ======")
            print(f"Temperatura: {temperatura} °C")
            print(f"Umidade: {umidade}%")
            print(f"Oxigênio: {oxigenio}%")
            print(f"Pressão: {pressao} kPa")
            print(f"Radiação: {radiacao} mSv")
            print(f"Luz: {luz}")
            print()
            condicao = "alerta"
            print("STATUS GERAL: ALERTA")
        elif temperatura >= 18 and temperatura < 22 and umidade >= 30 and umidade < 50 and oxigenio <= 2 and pressao >= 95 and pressao < 105 and radiacao < 70 and luz == 'n':
            print("====== STATUS DA CÁPSULA NORA ======")
            print(f"Temperatura: {temperatura} °C")
            print(f"Umidade: {umidade}%")
            print(f"Oxigênio: {oxigenio}%")
            print(f"Pressão: {pressao} kPa")
            print(f"Radiação: {radiacao} mSv")
            print(f"Luz: {luz}")
            print()
            condicao = "ideal"
            print("STATUS GERAL: CONDIÇÕES IDEAIS DE ARMAZENAMENTO")
        else:
            print("====== STATUS DA CÁPSULA NORA ======")
            print(f"Temperatura: {temperatura} °C")
            print(f"Umidade: {umidade}%")
            print(f"Oxigênio: {oxigenio}%")
            print(f"Pressão: {pressao} kPa")
            print(f"Radiação: {radiacao} mSv")
            print(f"Luz: {luz}")
            print()
            condicao = "intervenção"
            print("STATUS GERAL: INTERVENÇÃO NECESSÁRIA")

        return temperatura, umidade, oxigenio, pressao, luz, radiacao, condicao
    
def medidasProtecao():
    print()
    if len(listaTemperatura) == 0:
        print("Nenhum dado cadastrado. Por favor cadastre os dados da cápsula!")
        return

    temperatura = listaTemperatura[-1]
    umidade = listaUmidade[-1]
    oxigenio = listaOxigenio[-1]
    pressao = listaPressao[-1]
    luz = listaLuz[-1]
    radiacao = listaRadiacao[-1]
    print()
    print("===== MEDIDAS DE PROTEÇÃO DA CÁPSULA =====")
    print()

    if temperatura > 22:
        print("Temperatura acima do limite ideal detectada.")
        print()
        print("→ Sistema Peltier acionado.")
        print("→ Modo resfriamento ativado.")
        print("→ Temperatura interna sendo reduzida.")
        print()

    if temperatura < 18:
        print("Temperatura abaixo do limite ideal detectada.")
        print()
        print("→ Sistema Peltier acionado.")
        print("→ Modo aquecimento ativado.")
        print("→ Temperatura interna sendo elevada.")
        print()

    if umidade > 50:
        print("Umidade acima do limite ideal detectada.")
        print()
        print("→ Sistema Peltier acionado.")
        print("→ Processo de desumidificação iniciado.")
        print("→ Excesso de vapor sendo condensado.")
        print()

    if oxigenio > 2:
        print("Concentração de oxigênio acima do limite permitido.")
        print()
        print("→ Alerta de O₂ elevado emitido.")
        print("→ Válvula solenoide acionada.")
        print("→ Reinjeção de nitrogênio iniciada.")
        print("→ Atmosfera interna sendo corrigida.")
        print()

    if luz == "s":
        print("Entrada de luz detectada no interior da cápsula.")
        print()
        print("→ Buzzer de alerta acionado.")
        print("→ Possível falha na vedação identificada.")
        print("→ Recomenda-se inspeção da cápsula.")
        print()

    if pressao < 95:
        print("Queda de pressão detectada.")
        print()
        print("→ Alerta de possível vazamento emitido.")
        print("→ Integridade da vedação deve ser verificada.")
        print()

    if radiacao >= 70 and radiacao < 90:
        print("Nível de radiação acima do recomendado.")
        print()
        print("→ LED amarelo acionado.")
        print("→ Monitoramento intensificado.")
        print()

    if radiacao >= 90:
        print("Nível crítico de radiação detectado.")
        print()
        print("→ LED vermelho acionado.")
        print("→ Atenção imediata necessária.")
        print()

    if (18 <= temperatura <= 22 and 30 <= umidade <= 50 and oxigenio <= 2 and 95 <= pressao <= 105 and radiacao < 70 and luz == "n"):

        print("Todos os sensores estão operando dentro dos limites ideais.")
        print()
        print("→ LED verde acionado.")
        print("→ Nenhuma ação corretiva necessária.")
        print("→ Sistema operando normalmente.")
        print()
        print("STATUS: ESTÁVEL")

    else:
        print("AÇÃO EXECUTADA COM SUCESSO.")

def simulacao():
    print()
    if len(listaTemperatura) == 0:
        print("Nenhum dado cadastrado. Por favor cadastre os dados da cápsula!")
        return

    diasIdeal = 0
    diasAlerta = 0
    diasCritico = 0
    print()
    print("===== SIMULAÇÃO DE MISSÃO ESPACIAL =====")
    print()

    for i in range(len(listaTemperatura)):

        temperatura = listaTemperatura[i]
        umidade = listaUmidade[i]
        oxigenio = listaOxigenio[i]
        pressao = listaPressao[i]
        radiacao = listaRadiacao[i]
        luz = listaLuz[i]

        if radiacao >= 90:
            print(f"Dia {i+1} → CRÍTICO")
            diasCritico += 1

        elif (18 <= temperatura <= 22 and
              30 <= umidade <= 50 and
              oxigenio <= 2 and
              95 <= pressao <= 105 and
              radiacao < 70 and
              luz == "n"):

            print(f"Dia {i+1} → IDEAL")
            diasIdeal += 1

        else:
            print(f"Dia {i+1} → ALERTA")
            diasAlerta += 1

    print()
    print("===== RESULTADO DA MISSÃO =====")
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
        case 1:
            sobre()
        case 2:
            registrar_leituras()
        case 3:
            statusCapsula()
        case 4:
            medidasProtecao()
        case 5:
            relatorioGeral()
        case 6:
            simulacao()
        case 0:
            break
        case _:
            print("Valor Inválido!")


    print()
    menuPrincipal = input("Deseja voltar ao menu principal(s/n)? ").lower()
    if menuPrincipal != "s":
        print()
        print("Encerrando Sistema...")
        break