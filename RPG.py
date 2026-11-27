# Trabalho feito por: Leonardo Lima de Moura e Nicole de Lourdes da Paixão


import random
from abc import ABC, abstractmethod
from dataclasses import dataclass
from enum import Enum

class TipoHabilidade(Enum):
    ATAQUE_COMUM = ("Ataque comum", False)
    MAGIA = ("Magia (ataque especial)", True)
    DEFESA_COMUM = ("Defesa comum", False)
    DEFESA_MAGICA = ("Defesa mágica (defesa especial)", True)

    def __init__(self, rotulo, especial):
        self.rotulo = rotulo
        self.especial = especial


ATAQUES = (TipoHabilidade.ATAQUE_COMUM, TipoHabilidade.MAGIA)
DEFESAS = (TipoHabilidade.DEFESA_COMUM, TipoHabilidade.DEFESA_MAGICA)

class Habilidade:
    """Uma habilidade do personagem. A força sorteada varia de 1 até forca_maxima (<= 100)."""

    def __init__(self, tipo, forca_maxima, custo_energia=0):
        self.__tipo = tipo
        self.__forca_maxima = 1
        self.__custo_energia = 0
        self.forca_maxima = forca_maxima
        self.custo_energia = custo_energia

    @property
    def tipo(self):
        return self.__tipo

    @property
    def forca_maxima(self):
        return self.__forca_maxima

    @forca_maxima.setter
    def forca_maxima(self, valor):
        if not 1 <= valor <= 100:
            raise ValueError("A força deve estar entre 1 e 100.")
        self.__forca_maxima = valor

    @property
    def custo_energia(self):
        return self.__custo_energia

    @custo_energia.setter
    def custo_energia(self, valor):
        if valor < 0:
            raise ValueError("O custo de energia não pode ser negativo.")
        self.__custo_energia = valor

    def usar(self):
        """Sorteia a força da habilidade no intervalo de 1 a forca_maxima."""
        return random.randint(1, self.__forca_maxima)


class Energia:
    """Energia do personagem, sempre entre 0 e 100."""

    MAXIMA = 100

    def __init__(self):
        self.__valor = Energia.MAXIMA

    @property
    def valor(self):
        return self.__valor

    @property
    def zerada(self):
        return self.__valor <= 0

    def perder(self, quantidade):
        self.__valor = max(0, self.__valor - max(0, int(quantidade)))


@dataclass(frozen=True)
class ResultadoAcao:
    """Resultado de um ataque ou defesa."""

    personagem: str
    tipo: TipoHabilidade
    forca: int
    custo_energia: int

class Atacante(ABC):
    @abstractmethod
    def atacar(self, tipo):
        """Realiza um ataque e retorna um ResultadoAcao."""


class Defensor(ABC):
    @abstractmethod
    def defender(self, tipo):
        """Realiza uma defesa e retorna um ResultadoAcao."""

class Personagem(Atacante, Defensor):
    """Classe abstrata base de todos os personagens."""

    def __init__(self, nome, ataque_comum, defesa_comum, magia, defesa_magica,
                 custo_magia, custo_defesa_magica):
        self.__nome = nome
        self.__energia = Energia()
        self.__habilidades = {
            TipoHabilidade.ATAQUE_COMUM: Habilidade(TipoHabilidade.ATAQUE_COMUM, ataque_comum),
            TipoHabilidade.DEFESA_COMUM: Habilidade(TipoHabilidade.DEFESA_COMUM, defesa_comum),
            TipoHabilidade.MAGIA: Habilidade(TipoHabilidade.MAGIA, magia, custo_magia),
            TipoHabilidade.DEFESA_MAGICA: Habilidade(
                TipoHabilidade.DEFESA_MAGICA, defesa_magica, custo_defesa_magica),
        }

    @property
    def nome(self):
        return self.__nome

    @property
    def energia(self):
        return self.__energia.valor

    @property
    def vivo(self):
        return not self.__energia.zerada

    def habilidade(self, tipo):
        return self.__habilidades[tipo]
    
    @property
    @abstractmethod
    def classe(self):
        """Nome da classe/profissão do personagem."""

    @abstractmethod
    def grito_de_guerra(self):
        """Frase característica do personagem."""

    def ajustar_forca(self, tipo, forca):
        return forca

    def atacar(self, tipo):
        if tipo not in ATAQUES:
            raise ValueError("Tipo de ataque inválido.")
        return self.__usar(tipo)

    def defender(self, tipo):
        if tipo not in DEFESAS:
            raise ValueError("Tipo de defesa inválido.")
        return self.__usar(tipo)

    def __usar(self, tipo):
        hab = self.__habilidades[tipo]
        forca = min(100, self.ajustar_forca(tipo, hab.usar()))
        self.__energia.perder(hab.custo_energia)
        return ResultadoAcao(self.nome, tipo, forca, hab.custo_energia)

    def receber_dano(self, quantidade):
        self.__energia.perder(quantidade)

    def __str__(self):
        return f"{self.nome} ({self.classe})"


class Guerreiro(Personagem):
    def __init__(self):
        super().__init__("Thorin", 90, 80, 40, 30, custo_magia=12, custo_defesa_magica=10)

    @property
    def classe(self):
        return "Guerreiro"

    def grito_de_guerra(self):
        return "Pela glória do aço!"

    def ajustar_forca(self, tipo, forca):
        return forca + 10 if tipo is TipoHabilidade.ATAQUE_COMUM else forca


class Mago(Personagem):
    def __init__(self):
        super().__init__("Merlin", 30, 35, 100, 85, custo_magia=10, custo_defesa_magica=8)

    @property
    def classe(self):
        return "Mago"

    def grito_de_guerra(self):
        return "O conhecimento é poder!"

    def ajustar_forca(self, tipo, forca):
        return forca + 10 if tipo is TipoHabilidade.MAGIA else forca


class Arqueiro(Personagem):
    def __init__(self):
        super().__init__("Legolas", 85, 50, 50, 45, custo_magia=8, custo_defesa_magica=7)

    @property
    def classe(self):
        return "Arqueiro"

    def grito_de_guerra(self):
        return "Minha flecha nunca erra!"

    def ajustar_forca(self, tipo, forca):
        return forca + 5 if tipo in ATAQUES else forca


class Paladino(Personagem):
    def __init__(self):
        super().__init__("Arthur", 70, 85, 60, 75, custo_magia=9, custo_defesa_magica=8)

    @property
    def classe(self):
        return "Paladino"

    def grito_de_guerra(self):
        return "A luz guiará minha espada!"

    def ajustar_forca(self, tipo, forca):
        return forca + 10 if tipo is TipoHabilidade.DEFESA_MAGICA else forca


class Ladino(Personagem):
    def __init__(self):
        super().__init__("Sombra", 75, 45, 65, 40, custo_magia=8, custo_defesa_magica=6)

    @property
    def classe(self):
        return "Ladino"

    def grito_de_guerra(self):
        return "Você nem vai me ver chegando..."

    def ajustar_forca(self, tipo, forca):
        return forca + 8 if tipo is TipoHabilidade.MAGIA else forca


class Clerigo(Personagem):
    def __init__(self):
        super().__init__("Aurora", 35, 60, 85, 100, custo_magia=9, custo_defesa_magica=10)

    @property
    def classe(self):
        return "Clérigo"

    def grito_de_guerra(self):
        return "Que os deuses me protejam!"

    def ajustar_forca(self, tipo, forca):
        return forca + 5 if tipo in DEFESAS else forca
    
class Catalogo:
    def __init__(self, personagens):
        self.__personagens = list(personagens)

    def listar(self):
        return list(self.__personagens)

    def disponiveis(self, excluir=None):
        return [p for p in self.__personagens if p is not excluir]

    def sortear(self, excluir=None):
        return random.choice(self.disponiveis(excluir))

class Jogador(ABC):
    def __init__(self, nome):
        self.__nome = nome
        self.__personagem = None

    @property
    def nome(self):
        return self.__nome

    @property
    def personagem(self):
        return self.__personagem

    def definir_personagem(self, personagem):
        self.__personagem = personagem

    @abstractmethod
    def escolher_personagem(self, catalogo, excluir=None):
        """Escolhe um personagem do catálogo (diferente de 'excluir')."""

    @abstractmethod
    def escolher_ataque(self):
        """Retorna o TipoHabilidade do ataque escolhido."""

    @abstractmethod
    def escolher_defesa(self):
        """Retorna o TipoHabilidade da defesa escolhida."""


class JogadorHumano(Jogador):
    def escolher_personagem(self, catalogo, excluir=None):
        opcoes = catalogo.disponiveis(excluir)
        print("\n=== ESCOLHA SEU PERSONAGEM ===")
        print(f"{'#':<3}{'Personagem':<24}{'Atq':>5}{'Def':>5}{'Mag':>5}{'DMag':>6}")
        for i, p in enumerate(opcoes, 1):
            print(f"{i:<3}{str(p):<24}"
                  f"{p.habilidade(TipoHabilidade.ATAQUE_COMUM).forca_maxima:>5}"
                  f"{p.habilidade(TipoHabilidade.DEFESA_COMUM).forca_maxima:>5}"
                  f"{p.habilidade(TipoHabilidade.MAGIA).forca_maxima:>5}"
                  f"{p.habilidade(TipoHabilidade.DEFESA_MAGICA).forca_maxima:>6}")
        escolhido = opcoes[_ler_opcao("Número do personagem: ", len(opcoes)) - 1]
        self.definir_personagem(escolhido)
        return escolhido

    def escolher_ataque(self):
        return self.__menu("Escolha seu ataque:", ATAQUES)

    def escolher_defesa(self):
        return self.__menu("Escolha sua defesa:", DEFESAS)

    def __menu(self, titulo, tipos):
        print(f"\n{titulo}")
        for i, tipo in enumerate(tipos, 1):
            custo = self.personagem.habilidade(tipo).custo_energia
            extra = f"  [custa {custo} de energia]" if tipo.especial else ""
            print(f"  {i} - {tipo.rotulo}{extra}")
        return tipos[_ler_opcao("Opção: ", len(tipos)) - 1]


class JogadorComputador(Jogador):
    def escolher_personagem(self, catalogo, excluir=None):
        escolhido = catalogo.sortear(excluir)
        self.definir_personagem(escolhido)
        return escolhido

    def escolher_ataque(self):
        return random.choice(ATAQUES)

    def escolher_defesa(self):
        return random.choice(DEFESAS)
    
def _ler_opcao(mensagem, maximo):
    while True:
        texto = input(mensagem).strip()
        if texto.isdigit() and 1 <= int(texto) <= maximo:
            return int(texto)
        print(f"Opção inválida! Digite um número de 1 a {maximo}.")


def _barra(energia):
    cheios = energia // 5
    return "█" * cheios + "░" * (20 - cheios) + f" {energia:>3}/100"


class Jogo:
    FATOR_DANO = 0.5 

    def __init__(self, humano, computador, catalogo):
        self.__humano = humano
        self.__computador = computador
        self.__catalogo = catalogo

    def jogar(self):
        self.__preparar()
        atacante, defensor = self.__humano, self.__computador
        rodada = 1

        while True:
            print(f"\n{'=' * 60}\nRODADA {rodada}: {atacante.nome} ataca, {defensor.nome} defende")
            print("=" * 60)
            self.__rodada(atacante, defensor)
            self.__mostrar_status()

            if not defensor.personagem.vivo or not atacante.personagem.vivo:
                break
            atacante, defensor = defensor, atacante 
            rodada += 1

        self.__anunciar_vencedor()

    def __preparar(self):
        self.__humano.escolher_personagem(self.__catalogo)
        self.__computador.escolher_personagem(self.__catalogo, excluir=self.__humano.personagem)
        p1, p2 = self.__humano.personagem, self.__computador.personagem
        print(f"\nVocê escolheu: {p1} - \"{p1.grito_de_guerra()}\"")
        print(f"O computador escolheu: {p2} - \"{p2.grito_de_guerra()}\"")
        self.__mostrar_status()

    def __rodada(self, atacante, defensor):
        tipo_atq = atacante.escolher_ataque()
        tipo_def = defensor.escolher_defesa()

        ataque = atacante.personagem.atacar(tipo_atq)
        defesa = defensor.personagem.defender(tipo_def)

        print(f"\n{atacante.personagem.nome} usa {ataque.tipo.rotulo} -> poder {ataque.forca}"
              + (f" (perdeu {ataque.custo_energia} de energia)" if ataque.tipo.especial else ""))
        print(f"{defensor.personagem.nome} usa {defesa.tipo.rotulo} -> poder {defesa.forca}"
              + (f" (perdeu {defesa.custo_energia} de energia)" if defesa.tipo.especial else ""))

        if ataque.forca > defesa.forca:
            dano = max(1, int((ataque.forca - defesa.forca) * self.FATOR_DANO))
            defensor.personagem.receber_dano(dano)
            print(f"💥 Ataque bem-sucedido! {defensor.personagem.nome} perde {dano} de energia.")
        else:
            print(f"🛡️  {defensor.personagem.nome} defendeu o ataque!")

    def __mostrar_status(self):
        print("\n--- ENERGIA ---")
        for jogador in (self.__humano, self.__computador):
            p = jogador.personagem
            print(f"{p.nome:<10} {_barra(p.energia)}")

    def __anunciar_vencedor(self):
        h, c = self.__humano.personagem, self.__computador.personagem
        print("\n" + "=" * 60)
        if h.vivo:
            print(f"🏆 VOCÊ VENCEU! {h.nome} derrotou {c.nome}!")
        elif c.vivo:
            print(f"💀 VOCÊ PERDEU! {c.nome} derrotou {h.nome}.")
        else:
            print("⚔️  EMPATE! Os dois personagens caíram ao mesmo tempo.")
        print("=" * 60)

def criar_catalogo():
    return Catalogo([Guerreiro(), Mago(), Arqueiro(), Paladino(), Ladino(), Clerigo()])


def main():
    print("=" * 60)
    print("            RPG - BATALHA DE PERSONAGENS")
    print("=" * 60)
    try:
        nome = input("Digite seu nome: ").strip() or "Jogador"
        while True:
            jogo = Jogo(JogadorHumano(nome), JogadorComputador("Computador"), criar_catalogo())
            jogo.jogar()
            if input("\nJogar novamente? (s/n): ").strip().lower() != "s":
                break
    except (EOFError, KeyboardInterrupt):
        pass
    print("\nObrigado por jogar!")


if __name__ == "__main__":
    main()
