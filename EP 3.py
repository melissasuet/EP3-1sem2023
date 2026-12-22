from random import seed, randrange


# locais
locais = ['Agudos', 'Alambari', 'Altinopolis', 'Aluminio', 'Barbosa'
 'Bariri', 'Barra Bonita', 'Barretos', 'Barrinha', 'Candido Rodrigues',
 'Dracena', 'Fartura', 'Fernandopolis', 'Hortolandia', 'Lavinia',
 'Lavrinhas', 'Nantes', 'Narandiba', 'Nhandeara', 'Nipoa',
 'Ouroeste', 'Queiroz', 'Queluz', 'Quintana', 'Rancharia',
 'Sumare', 'Tabapua', 'Tabatinga', 'Urupes', 'Valentim Gentil'
 ]
# profissões
profiss = ['Professor e.m.', 'Faxineiro', 'Mecanico', 'Motorista',
 'Pedreiro', 'Professor e.s.', 'Eletricista', 'Enfermeiro',
 'Analista rh', 'Mestre de Obras', 'Operador', 'Farmaceutico',
 'Soldador', 'Analista Suporte', 'Contador', 'Programador',
 'Gerente adm', 'Gerente com', 'Analista sistemas', 'Medico'
 ]
# nomes
n1 = ["Felicia", "Catulo", "Osmund", "Artmio", "Senizio", "Tilenio"]
n2 = ["Cartuxo", "Olambro", "Romulo", "Ambulo", "Atomon", "Virino"]
n3 = [" Sereno", " Soterno", " Moncoes", " Oscaran", " Topovi", " Talento", ""]
n4 = [" Lasmia", " Mantega", " Casas", " Lorentao", " Melkioz", " Motivio", ""]
# Gera um registro com nome, profissão e local
# Conteúdo randômico baseado em seu NUSP


def GeraRegistro():
 global n1, n2, n3, n4, locais, profiss
 # nome
 nome = n1[randrange(6)] + ' ' + n2[randrange(6)] +\
 n3[randrange(7)] + n4[randrange(7)]
 prof = profiss[randrange(len(profiss))]
 loc = locais[randrange(len(locais))]
 return nome + ',' + prof + ',' + loc
 

def GeraArquivo(nomearq):
 # randomize
 seed(14801354)
 # abre arquivo para gravação
 arq = open(nomearq, "w")
 # grava nreg linhas
 for k in range(200):
     reg = GeraRegistro()
     arq.write(reg + '\n')
     # mostra registro gerado e gravado
     print(k + 1, " - ", reg)
 # fecha arquivo
 arq.close()

 
def LeiaArq(NomeArq):
 # Lê e retorna uma matriz contendo todas as linhas do arquivo
 # Cada linha conterá:
 # mat[][0] - str - nome
 # mat[][1] - str - profissão
 # mat[][2] - str - local
 # Retorna None se houve algum erro na leitura.
 mat = [] # inicia a matriz
 # abrir o arquivo para leitura
 try:
     arq = open(NomeArq, "r")
      # ler cada uma das linhas do arquivo
     for linha in arq:
         lin = linha[:len(linha) - 1] # retira o \n do final
         v = lin.split(',')# separa os elementos da string
         mat.append(v) # adiciona uma nova linha a matriz
     arq.close()
 except:
     print("Erro na abertura do arquivo (open)")
 return mat


def Busca_nome(snome,sprof,slocal,Arq):
 LArq = LeiaArq(Arq)
 resultados = []
 for linha in LArq:
     nome, profissão, local = linha
     if (
         (snome == "" or snome.lower() in nome.lower()) and
         (sprof == "" or sprof.lower() in profissão.lower()) and
         (slocal == "" or slocal.lower() in local.lower())
        ):
         resultados.append((nome.capitalize(), profissão.capitalize(), local.capitalize()))
 if resultados:
     print("Resultados:")
     print("{:<40} {:<20} {:<20}".format("Nome", "Profissão", "Local"))
     print("-" * 60)
     for resultado in resultados:
          print("{:<40} {:<20} {:<20}".format(resultado[0], resultado[1], resultado[2]))
 else:
        print("Nenhum resultado encontrado.")
 return resultados


while True:
    nome_arq = input("Entre com o nome do arquivo .txt:")
    snome=input("Entre com o nome ou parte:")
    sprof=input("Entre com a profissão ou parte:")
    slocal=input("Entre com local ou parte:")
    if snome==sprof==slocal=="": break
    Busca_nome(snome,sprof,slocal,nome_arq)
     
