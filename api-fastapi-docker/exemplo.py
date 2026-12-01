from fastapi import FastAPI

app = FastAPI()

alunos = {
   1:{"nome":"Maria","cod":"1234","disciplina":"soa"},
   2:{"nome":"Joao","cod":"4321","disciplina":"gc"},
   3:{"nome":"Jose","cod":"5432","disciplina":"ad"},
}

@app.get("/")

def home():
  return "Minha API - GET"

@app.get("/aluno/{id_aluno}")
def get_aluno(id_aluno: int):
    return alunos[id_aluno]
