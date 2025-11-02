# PARTE I -  Recebimento da data atual
from datetime import date
from random import randint
# hoje = date.today()
# print (hoje)

# anoAtual = hoje.year
# mesAtual = hoje.month
# diaAtual = hoje.day
# diaSemAtual = date.today().weekday()

anoAtualNum = date.today().year
mesAtualNum = date.today().month
diaAtualNum = date.today().day
diaSemAtualNum = date.today().weekday()

print(anoAtualNum)
# print (type(anoAtual))
print(mesAtualNum)
# print (type(mesAtual))
print(diaAtualNum)
# print (type(diaAtual))
print(diaSemAtualNum)
# print (type(diaSemAtual))

global anoAtualGregor
global diaAtualGregor
global diaSemAtualGregor

# anoAtualGregor = None
# mesAtualGregor = "vazio"
# diaAtualGregor = None
# diaSemAtualGregor = None

MES_CAL_GREGOR = ('Janeiro', 'Fevereiro', 'Março', 'Abril', 'Maio', 'Junho',
                  'Julho', 'Agosto', 'Setembro', 'Outubro', 'Novembro', 'Dezembro')

DIA_SEM_CAL_GREGOR = ('Segunda-Feira', 'Terça-Feira', 'Quarta-Feira', 'Quinta-Feira',
                      'Sexta-Feira', 'Sábado', 'Domingo')   

DIA_SEM_CAL_HINDU = ('Somavāsara', 'maṅgalavāsara', 'budhavāsara', 'guruvāsara',
                     'śukravāsara', 'śanivāsara', 'ravivāsara')
DIA_SEM_ASTRO = ('Lua', 'Marte', 'Mercúrio', 'Jupiter', 'Vênus', 'Saturno', 'Sol')
DIA_SEM_DEUS = ('Shiva', 'Hanuman', 'Ganesha', 'Bhihaspati', 'Mahalakshmi', 'Shani Dev', 'Surya')
DIA_SEM_COR = ('Branco', 'Laranja', 'Verde', 'Amarelo', 'Branco', 'Preto', 'Vermelho')



def mes():
    global mesAtualGregor
    mesAtualGregor = MES_CAL_GREGOR[mesAtualNum-1]
    

mes()
print("O mês atual do calendário Gregoriano é " + mesAtualGregor)

def semana ():
    print("O Dia da semana no calendário Gregoriano é " + DIA_SEM_CAL_GREGOR[diaSemAtualNum]);
    print("Dia da semana no calendário Hindu é " + DIA_SEM_CAL_HINDU[diaSemAtualNum]);
    print("Dia da semana no calendário Astrológico é " + DIA_SEM_ASTRO[diaSemAtualNum]);
    print("Dia da semana no calendário dos Deuses é " + DIA_SEM_DEUS[diaSemAtualNum]);
    print("Dia da semana na tabela de Cores é " + DIA_SEM_COR[diaSemAtualNum]);

semana();
'''
#Teste Automatizado

#PARTE II - Verificação do ano de Kali Yuga corrente

kaliYuhaInicioAno = 3102
kaliYugaInicioMes = 1
kaliYugaInicioDia = 23
anoKaliYuga = 0

mesAtual = randint(1,12)
diaAtual = randint(1,31)

if mesAtual > kaliYugaInicioMes:
    anoKaliYuga = kaliYuhaInicioAno + anoAtual
    print(anoKaliYuga)
elif mesAtual == kaliYugaInicioMes:
    if diaAtual >= kaliYugaInicioDia:
        anoKaliYuga = kaliYuhaInicioAno + anoAtual
        print(anoKaliYuga)
    else:
        anoKaliYuga = kaliYuhaInicioAno + anoAtual - 1
        print(anoKaliYuga)

diaSemAtual = randint(0,6) #atribuição para teste

#VERIFICAÇÃO DO DIA DA SEMANA

if diaSemAtual == 0:
    print("Somavāsara (Segunda-Feira)")
    print("Astro: Lua")
    print("Deus: Shiva")
    print("Cor: Branco")
elif diaSemAtual == 1:
    print("maṅgalavāsara (Terça-Feira)")
    print("Astro: Marte")
    print("Deus: Hanuman")
    print("Cor: Laranja")
elif diaSemAtual == 2:
    print("budhavāsara (Quarta-Feira)")
    print("Astro: Mercúrio")
    print("Deus: Ganesha")
    print("Cor: Verde")
elif diaSemAtual == 3:
    print("guruvāsara (Quinta-Feira)")
    print("Astro: Jupiter")
    print("Deus: Bhihaspati")
    print("Cor: Amarelo")
elif diaSemAtual == 4:
    print("śukravāsara (Sexta-Feira)")
    print("Astro: Vênus")
    print("Deus: Mahalakshmi")
    print("Cor: Branco")
elif diaSemAtual == 5:
    print("śanivāsara (Sábado)")
    print("Astro: Saturno")
    print("Deus: Shani Dev")
    print("Cor: Preto")
else:
    print("ravivāsara (Domingo)")
    print("Astro: Sol")
    print("Deus: Surya")
    print("Cor: Vermelho")


#mesAtual = randint(1, 12)
#diaAtual = randint(1, 31)
print(mesAtual)
print(diaAtual)

#VERIFICAÇÃO DO MÊS 

if mesAtual == 3:
    print("Mês no calendário Gregoriano: Março")
    if diaAtual >= 21:
        print("Mês no calendário Hindu: Chaitra")
    else:
        print("Mês no calendário Hindu: Phãlguna")
    if diaAtual >= 13:
        print("O Sol está no signo Védico de Meena ")
    else:
        print("O Sol está no signo Védico de Khumbha ")

elif mesAtual == 4:
    print("Mês no calendário Gregoriano: Abril")
    if diaAtual >= 21:
        print("Mês no calendário Hindu: vaishākha")
    else:
        print("Mês no calendário Hindu: Chaitra")
    
    if diaAtual >= 14:
        print("O Sol está no signo Védico de Mesha ")
    else:
        print("O Sol está no signo Védico de Meena")
elif mesAtual == 5:
    print("Mês no calendário Gregoriano: Maio")
    if diaAtual >= 22:
        print("Mês no calendário Hindu: jyaishtha")
    else:
        print("Mês no calendário Hindu: vaishākha")
    
    if diaAtual >= 15:
        print("O Sol está no signo Védico de Vrishabha ")
    else:
        print("O Sol está no signo Védico de Mesha")

elif mesAtual == 6:
    print("Mês no calendário Gregoriano: Junho")
    if diaAtual >= 22:
        print("Mês no calendário Hindu: āshādha")
    else:
        print("Mês no calendário Hindu: jyaishtha")
    if diaAtual >= 14:
        print("O Sol está no signo Védico de Mithuna ")
    else:
        print("O Sol está no signo Védico de Vrishabha ")

elif mesAtual == 7:
    print("Mês no calendário Gregoriano: Julho")
    if diaAtual >= 23:
        print("Mês no calendário Hindu: shrāvana")
    else:
        print("Mês no calendário Hindu: āshādha")
    if diaAtual >= 15:
        print("O Sol está no signo Védico de Karkataka ")
    else:
        print("O Sol está no signo Védico de Mithuna ")

elif mesAtual == 8:
    print("Mês no calendário Gregoriano: Agosto")
    if diaAtual >= 23:
        print("Mês no calendário Hindu: bhādrapada")
    else:
        print("Mês no calendário Hindu: shrāvana")
    if diaAtual >= 16:
        print("O Sol está no signo Védico de Shimha ")
    else:
        print("O Sol está no signo Védico de Karkataka ")

elif mesAtual == 9:
    print("Mês no calendário Gregoriano: Setembro")
    if diaAtual >= 23:
        print("Mês no calendário Hindu: āshwin")
    else:
        print("Mês no calendário Hindu: bhādrapada")
    if diaAtual >= 16:
        print("O Sol está no signo Védico de Kanya ")
    else:
        print("O Sol está no signo Védico de Shimha ")

elif mesAtual == 10:
    print("Mês no calendário Gregoriano: Outubro")
    if diaAtual >= 23:
        print("Mês no calendário Hindu: kārtika")
    else:
        print("Mês no calendário Hindu: āshwin")
    if diaAtual >= 16:
        print("O Sol está no signo Védico de Thula ")
    else:
        print("O Sol está no signo Védico de Kanya ")

elif mesAtual == 11:
    print("Mês no calendário Gregoriano: Novembro")
    if diaAtual >= 22:
        print("Mês no calendário Hindu: agrahayana")
    else:
        print("Mês no calendário Hindu: kārtika")
    if diaAtual >= 15:
        print("O Sol está no signo Védico de Vrishkha ")
    else:
        print("O Sol está no signo Védico de Thula ")

elif mesAtual == 12:
    print("Mês no calendário Gregoriano: Dezembro")
    if diaAtual >= 22:
        print("Mês no calendário Hindu: pausha")
    else:
        print("Mês no calendário Hindu: agrahayana")
    if diaAtual >= 15:
        print("O Sol está no signo Védico de Dhanus ")
    else:
        print("O Sol está no signo Védico de Vrishkha ")

elif mesAtual == 1:
    print("Mês no calendário Gregoriano: Janeiro")
    if diaAtual >= 21:
        print("Mês no calendário Hindu: māgha")
    else:
        print("Mês no calendário Hindu: pausha")
    if diaAtual >= 15:
        print("O Sol está no signo Védico de Makara ")
    else:
        print("O Sol está no signo Védico de Dhanus ")

else:
    print("Mês no calendário Gregoriano: Fevereiro")
    if diaAtual >= 20:
        print("Mês no calendário Hindu: phālguna")
    else:
        print("Mês no calendário Hindu: māgha")
    if diaAtual >= 13:
        print("O Sol está no signo Védico de Khumbha ")
    else:
        print("O Sol está no signo Védico de Makara ")


#VERIFICAÇÃO DO SIGNO

'''
