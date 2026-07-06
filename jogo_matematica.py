import random
import time
from typing import Tuple, List

class JogoMatematica:
    """Jogo de matemática interativo para alunos do 6º ano"""
    
    def __init__(self):
        self.pontuacao = 0
        self.questoes_respondidas = 0
        self.acertos = 0
        self.tempo_inicio = 0
        
    def limpar_tela(self):
        """Limpa a tela do console"""
        import os
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def mostrar_menu_principal(self):
        """Exibe o menu principal do jogo"""
        self.limpar_tela()
        print("=" * 50)
        print("🎮 JOGO DE MATEMÁTICA - 6º ANO 🎮")
        print("=" * 50)
        print("\nEscolha o modo de jogo:")
        print("1 - Adição e Subtração")
        print("2 - Multiplicação e Divisão")
        print("3 - Números Decimais")
        print("4 - Frações")
        print("5 - Potências e Raízes")
        print("6 - Modo Desafio (Todas as operações)")
        print("0 - Sair")
        print("\n" + "=" * 50)
        
    def gerar_questao_adicao_subtracao(self) -> Tuple[str, float]:
        """Gera uma questão de adição ou subtração"""
        num1 = random.randint(10, 100)
        num2 = random.randint(10, 100)
        operacao = random.choice(['+', '-'])
        
        if operacao == '+':
            resposta = num1 + num2
            questao = f"{num1} + {num2} = ?"
        else:
            resposta = num1 - num2
            questao = f"{num1} - {num2} = ?"
        
        return questao, resposta
    
    def gerar_questao_multiplicacao_divisao(self) -> Tuple[str, float]:
        """Gera uma questão de multiplicação ou divisão"""
        num1 = random.randint(2, 12)
        num2 = random.randint(2, 12)
        operacao = random.choice(['×', '÷'])
        
        if operacao == '×':
            resposta = num1 * num2
            questao = f"{num1} × {num2} = ?"
        else:
            resposta = num1
            num2 = num1 * random.randint(2, 10)
            questao = f"{num2} ÷ {num1} = ?"
        
        return questao, resposta
    
    def gerar_questao_decimais(self) -> Tuple[str, float]:
        """Gera uma questão com números decimais"""
        num1 = round(random.uniform(1, 20), 1)
        num2 = round(random.uniform(1, 20), 1)
        operacao = random.choice(['+', '-'])
        
        if operacao == '+':
            resposta = round(num1 + num2, 1)
            questao = f"{num1} + {num2} = ?"
        else:
            resposta = round(num1 - num2, 1)
            questao = f"{num1} - {num2} = ?"
        
        return questao, resposta
    
    def gerar_questao_fracoes(self) -> Tuple[str, str]:
        """Gera uma questão com frações"""
        num1 = random.randint(1, 10)
        den1 = random.randint(2, 10)
        num2 = random.randint(1, 10)
        den2 = random.randint(2, 10)
        operacao = random.choice(['+', '-'])
        
        if operacao == '+':
            # Resultado da soma de frações
            num_resultado = (num1 * den2) + (num2 * den1)
            den_resultado = den1 * den2
            questao = f"{num1}/{den1} + {num2}/{den2} = ?/?"
        else:
            # Resultado da subtração de frações
            num_resultado = (num1 * den2) - (num2 * den1)
            den_resultado = den1 * den2
            questao = f"{num1}/{den1} - {num2}/{den2} = ?/?"
        
        # Simplificar a fração
        from math import gcd
        divisor = gcd(abs(num_resultado), den_resultado)
        num_resultado //= divisor
        den_resultado //= divisor
        
        resposta = f"{num_resultado}/{den_resultado}"
        return questao, resposta
    
    def gerar_questao_potencias_raizes(self) -> Tuple[str, float]:
        """Gera uma questão com potências ou raízes"""
        tipo = random.choice(['potencia', 'raiz'])
        
        if tipo == 'potencia':
            base = random.randint(2, 10)
            expoente = random.randint(2, 4)
            resposta = base ** expoente
            questao = f"{base}^{expoente} = ?"
        else:
            resposta = random.randint(2, 10)
            radicando = resposta ** 2
            questao = f"√{radicando} = ?"
        
        return questao, resposta
    
    def processar_resposta(self, resposta_usuario, resposta_correta, tipo_resposta='numero') -> bool:
        """Verifica se a resposta do usuário está correta"""
        try:
            if tipo_resposta == 'numero':
                return float(resposta_usuario) == resposta_correta
            elif tipo_resposta == 'fracao':
                return resposta_usuario.strip() == resposta_correta
        except:
            return False
    
    def jogar_modo(self, modo: int, num_questoes: int = 5):
        """Executa o modo de jogo escolhido"""
        self.limpar_tela()
        
        modos = {
            1: "Adição e Subtração",
            2: "Multiplicação e Divisão",
            3: "Números Decimais",
            4: "Frações",
            5: "Potências e Raízes",
            6: "Desafio (Todas as operações)"
        }
        
        print(f"\n🎯 Modo: {modos[modo]}")
        print(f"📊 Responda {num_questoes} questões\n")
        time.sleep(1)
        
        self.pontuacao = 0
        self.acertos = 0
        
        for i in range(num_questoes):
            print(f"\nQuestão {i + 1}/{num_questoes}")
            print("-" * 40)
            
            # Gerar questão conforme o modo
            if modo == 1:
                questao, resposta = self.gerar_questao_adicao_subtracao()
                tipo = 'numero'
            elif modo == 2:
                questao, resposta = self.gerar_questao_multiplicacao_divisao()
                tipo = 'numero'
            elif modo == 3:
                questao, resposta = self.gerar_questao_decimais()
                tipo = 'numero'
            elif modo == 4:
                questao, resposta = self.gerar_questao_fracoes()
                tipo = 'fracao'
            elif modo == 5:
                questao, resposta = self.gerar_questao_potencias_raizes()
                tipo = 'numero'
            else:  # Modo 6 - Desafio
                opcao = random.randint(1, 5)
                if opcao == 1:
                    questao, resposta = self.gerar_questao_adicao_subtracao()
                    tipo = 'numero'
                elif opcao == 2:
                    questao, resposta = self.gerar_questao_multiplicacao_divisao()
                    tipo = 'numero'
                elif opcao == 3:
                    questao, resposta = self.gerar_questao_decimais()
                    tipo = 'numero'
                elif opcao == 4:
                    questao, resposta = self.gerar_questao_fracoes()
                    tipo = 'fracao'
                else:
                    questao, resposta = self.gerar_questao_potencias_raizes()
                    tipo = 'numero'
            
            print(f"❓ {questao}")
            
            if tipo == 'fracao':
                resposta_usuario = input("Sua resposta (formato: a/b): ").strip()
            else:
                resposta_usuario = input("Sua resposta: ").strip()
            
            if self.processar_resposta(resposta_usuario, resposta, tipo):
                print("✅ Correto!")
                self.acertos += 1
                self.pontuacao += 10
            else:
                print(f"❌ Incorreto! A resposta correta é: {resposta}")
                self.pontuacao += 0
        
        self.questoes_respondidas += num_questoes
        self.exibir_resultado(num_questoes)
    
    def exibir_resultado(self, num_questoes: int):
        """Exibe o resultado da rodada"""
        print("\n" + "=" * 40)
        print("📈 RESULTADO DA RODADA")
        print("=" * 40)
        print(f"Acertos: {self.acertos}/{num_questoes}")
        percentual = (self.acertos / num_questoes) * 100
        print(f"Percentual: {percentual:.1f}%")
        print(f"Pontuação: {self.pontuacao} pontos")
        print("=" * 40)
        input("\nPressione Enter para continuar...")
    
    def exibir_estatisticas_finais(self):
        """Exibe as estatísticas finais do jogo"""
        self.limpar_tela()
        print("\n" + "=" * 50)
        print("🏆 ESTATÍSTICAS FINAIS 🏆")
        print("=" * 50)
        print(f"Total de questões respondidas: {self.questoes_respondidas}")
        print(f"Total de acertos: {self.acertos}")
        if self.questoes_respondidas > 0:
            percentual_total = (self.acertos / self.questoes_respondidas) * 100
            print(f"Percentual de acerto: {percentual_total:.1f}%")
        print(f"Pontuação total: {self.pontuacao} pontos")
        print("=" * 50)
        
        # Mensagem de motivação
        if self.questoes_respondidas > 0:
            percentual = (self.acertos / self.questoes_respondidas) * 100
            if percentual == 100:
                print("\n🌟 Perfeito! Você é um mestre em matemática! 🌟")
            elif percentual >= 80:
                print("\n⭐ Excelente desempenho! Continue assim! ⭐")
            elif percentual >= 60:
                print("\n👍 Bom trabalho! Pratique mais para melhorar! 👍")
            else:
                print("\n📚 Continue estudando! Você consegue! 📚")
        
        print()
    
    def iniciar(self):
        """Inicia o jogo"""
        while True:
            self.mostrar_menu_principal()
            escolha = input("\nDigite sua escolha: ").strip()
            
            if escolha == '0':
                self.exibir_estatisticas_finais()
                print("Obrigado por jogar! Até logo! 👋\n")
                break
            elif escolha in ['1', '2', '3', '4', '5', '6']:
                modo = int(escolha)
                num_questoes = 5
                self.jogar_modo(modo, num_questoes)
            else:
                print("\n❌ Opção inválida! Tente novamente.")
                time.sleep(1)


def main():
    """Função principal"""
    jogo = JogoMatematica()
    jogo.iniciar()


if __name__ == "__main__":
    main()
