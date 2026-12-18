while True:
    mod = input("escolha 1-Media, 2-Moda, 3-Mediana, 4-Aplitude e 5-Variancia: ")
    if mod == "1":
        while True:
        
            entrada = input("Digite os números separados por vírgula: ")

            numeros = [float(numero.strip()) for numero in entrada.split(",")]

            media = sum(numeros) / len(numeros)

            print("Média :", media)

            break

    elif mod == "2":
        while True:
            entrada = input("Digite os números separados por vírgula: ")

            numeros = [float(numero.strip()) for numero in entrada.split(",")]

            contagens = {}

            for numero in numeros:

                if numero in contagens:
             
                    contagens[numero] += 1

                else:
             
                    contagens[numero] = 1

            maior_contagem = max(contagens.values())

            modas = []
            
            for numero, quantidade in contagens.items():
                 
                 if quantidade == maior_contagem:
                     modas.append(numero)

            print("Moda:", modas)

            break

    elif mod == "3":
        while True:
            entrada = input("Digite os números separados por vírgula: ")

            numeros = [float(numero.strip()) for numero in entrada.split(",")]

            numeros.sort()

            n = len(numeros)

            if n % 2 == 0:
                mediana = (numeros[n // 2 - 1] + numeros[n // 2]) / 2
            else:
                mediana = numeros[n // 2]

            print("Mediana:", mediana)

            break

    elif mod == "4":
        while True:
            modo = input("1-Aplitude, 2-Interquartica, 3-Decilica e 4-Classes: ")

            if modo == "1":
                
                entrada = input("Digite os números separados por vírgula: ")

                numeros = [float(numero.strip()) for numero in entrada.split(",")]
                print("Amplitude:", max(numeros) - min(numeros))

            elif modo == "2":

               entrada = input("Digite os números separados por vírgula: ")
               numeros = [float(numero.strip()) for numero in entrada.split(",")]
               numeros.sort()

               n = len(numeros)

               def calcular_mediana(valores):
                 tamanho = len(valores)
                 meio = tamanho // 2

                 if tamanho % 2 == 0:
                   return (valores[meio - 1] + valores[meio]) / 2
                 else:
                    return valores[meio]

               mediana_geral = calcular_mediana(numeros)

               if n % 2 == 0:
                 metade_inferior = numeros[:n // 2]
                 metade_superior = numeros[n // 2:]
               else:
                 metade_inferior = numeros[:n // 2]
                 metade_superior = numeros[n // 2 + 1:]

               q1 = calcular_mediana(metade_inferior)
               q3 = calcular_mediana(metade_superior)

               amplitude_interquartil = q3 - q1

               print("Q1:", q1)
               print("Q3:", q3)
               print("Interquartil:", amplitude_interquartil)

            elif modo == "3":

                entrada = input("Digite os números separados por vírgula: ")

                numeros = [float(numero.strip()) for numero in entrada.split(",")]

                def percentil(numeros, porcentagem):
                    ordenados = sorted(numeros)
                    posicao = (len(ordenados) - 1) * porcentagem / 100

                    indice_inferior = int(posicao)
                    indice_superior = min(indice_inferior + 1, len(ordenados) - 1)

                    fracao = posicao - indice_inferior

                    return (
                        ordenados[indice_inferior] * (1 - fracao)
                        + ordenados[indice_superior] * fracao
                    )

                p10 = percentil(numeros, 10)
                p90 = percentil(numeros, 90)
                amplitude_interdecilica = p90 - p10

                print("P10:", p10)
                print("P90:", p90)
                print("Amplitude interdecílica:", amplitude_interdecilica)

            elif modo == "4":
                
                entrada = input("Digite os números separados por vírgula: ")
                numeros = [float(numero.strip()) for numero in entrada.split(",")]
                A = (max(numeros) - min(numeros))

                quanttidade_classes = int(input("Digite a quantidade de classes: "))
                print("Classes:", A / quanttidade_classes)
                

            else:

                print("Opção inválida. Por favor, escolha uma das opções disponíveis.")

            continue_choice = input("Deseja calcular outra amplitude? (s/n): ").upper()
            if continue_choice != 'S':
                break
    
    elif mod == "5":
        while True:
           modo = input("1-Variancia Populacional, 2-Variancia Amostral: ")

           if modo == "1":
               
                entrada = input("Digite os números separados por vírgula: ")

                numeros = [float(numero.strip()) for numero in entrada.split(",")]

                media = sum(numeros) / len(numeros)

                variancia_populacional = sum((x - media) ** 2 for x in numeros) / len(numeros)

                print("Variância Populacional:", variancia_populacional)

           elif modo == "2":
                entrada = input("Digite os números separados por vírgula: ")

                numeros = [float(numero.strip()) for numero in entrada.split(",")]

                media = sum(numeros) / len(numeros)

                variancia_amostral = sum((x - media) ** 2 for x in numeros) / (len(numeros) - 1)
                print("Variância Amostral:", variancia_amostral)


           else:
                print("Opção inválida. Por favor, escolha uma das opções disponíveis.")
            
                continue_choice = input("Deseja calcular outra variância? (s/n): ").upper()
                if continue_choice != 'S':
                    break

    else:
                    print("Opção inválida. Por favor, escolha uma das opções disponíveis.")
                
                    continue_choice = input("Deseja calcular alguma estatistica(s/n): ").upper()
                    if continue_choice != 'S':
                        break