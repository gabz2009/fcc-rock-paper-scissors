# The example function below keeps track of the opponent's history and plays whatever the opponent played two plays ago. It is not a very good player so you will need to change the code to pass the challenge.
ganha_a = {"R":"P","P":"S","S":"R"}

def player(prev_play, opponent_history=[], my_history=[], previsoes=[{}], pontos=[{}]):
    
    if prev_play=="":
        opponent_history.clear()
        my_history.clear()
        previsoes[0].clear()
        pontos[0] = {"quincy": 0, "kris": 0, "mrugesh": 0, "abbey": 0}
    else:
        opponent_history.append(prev_play)
        for nome, prevista in previsoes[0].items():
            if prevista == prev_play:
                pontos[0][nome] +=1

    previsoes[0] = {
        "quincy" : estrategia_quincy(opponent_history),
        "kris" : estrategia_kris(my_history),
        "mrugesh" : estrategia_mrugesh(my_history),
        "abbey" : estrategia_abbey(my_history)
    }

    escolha = max(pontos[0], key=pontos[0].get)
    previsao = previsoes[0][escolha]
    guess = ganha_a[previsao]
    my_history.append(guess)
    return guess

def estrategia_quincy(opponent_history):
    if len(opponent_history) >= 5:
        return opponent_history[-5]
    return "R"

def estrategia_kris(my_history):
    if len(my_history) >= 1:
        return ganha_a[my_history[-1]]
    return "P"

def estrategia_mrugesh(my_history):
    if len(my_history)==0:
        return "R"

    ultimas = my_history[-10:]
    freq = max(set(ultimas), key=ultimas.count)
    return ganha_a[freq]

def estrategia_abbey(my_history, play_order=[{
              "RR": 0,
              "RP": 0,
              "RS": 0,
              "PR": 0,
              "PP": 0,
              "PS": 0,
              "SR": 0,
              "SP": 0,
              "SS": 0,
          }]):
    if len(my_history)==0:
        for par in play_order[0]:
            play_order[0][par] = 0
    
    sequencia = ["R"] + my_history

    last_two = "".join(sequencia[-2:])
    if len(last_two) == 2:
        play_order[0][last_two] += 1

    ultima = sequencia[-1]
    potential_plays = [ultima + "R", ultima + "P", ultima + "S"]

    sub_order = {
        k: play_order[0][k]
        for k in potential_plays 
    }

    my_play = max(sub_order, key = sub_order.get)[-1:]

    return ganha_a[my_play]

    