import networkx as nx
from community import community_louvain

class GrafoSocial:

    def __init__(self, ponderado=False):
      
        self.grafo = nx.Graph()
        self.ponderado = ponderado



    def adicionar_usuario(self, usuario):
   
        if usuario not in self.grafo:
            self.grafo.add_node(usuario)
            return f"Usuário '{usuario}' adicionado."
        return f"Usuário '{usuario}' já existe."

    def remover_usuario(self, usuario):
        """Remove um usuário (vértice) e todas as suas conexões do grafo."""
        if usuario in self.grafo:
            self.grafo.remove_node(usuario)
            return f"Usuário '{usuario}' removido."
        return f"Usuário '{usuario}' não encontrado."

    

    def adicionar_conexao(self, usuario1, usuario2, peso=None):
      
        if usuario1 not in self.grafo or usuario2 not in self.grafo:
            return "Erro: Um ou ambos os usuários não existem no grafo."

        if self.grafo.has_edge(usuario1, usuario2):
            return f"Conexão entre '{usuario1}' e '{usuario2}' já existe."

        if self.ponderado and peso is not None:
            self.grafo.add_edge(usuario1, usuario2, weight=peso)
            return f"Conexão ponderada entre '{usuario1}' e '{usuario2}' adicionada com peso {peso}."
        else:
            self.grafo.add_edge(usuario1, usuario2)
            return f"Conexão entre '{usuario1}' e '{usuario2}' adicionada."

    def remover_conexao(self, usuario1, usuario2):
        """Remove uma conexão (aresta) entre dois usuários."""
        if self.grafo.has_edge(usuario1, usuario2):
            self.grafo.remove_edge(usuario1, usuario2)
            return f"Conexão entre '{usuario1}' e '{usuario2}' removida."
        return f"Conexão entre '{usuario1}' e '{usuario2}' não existe."


    def consultar_amigos(self, usuario):
        """Retorna a lista de amigos (vizinhos) de um usuário."""
        if usuario not in self.grafo:
            return f"Erro: Usuário '{usuario}' não encontrado."
        return list(self.grafo.neighbors(usuario))


    def verificar_conexao(self, usuario1, usuario2):
        """Verifica se existe uma conexão direta (aresta) entre dois usuários."""
        if usuario1 not in self.grafo or usuario2 not in self.grafo:
            return "Erro: Um ou ambos os usuários não existem no grafo."
        return self.grafo.has_edge(usuario1, usuario2)

    # --- Requisito: Sugerir conexões (amigos de amigos) ---

    def sugerir_conexoes(self, usuario):
        """
        Sugere conexões (amigos de amigos) para um usuário.
        Retorna uma lista de usuários que não são amigos diretos, mas têm amigos em comum,
        ordenados pelo número de amigos em comum.
        """
        if usuario not in self.grafo:
            return f"Erro: Usuário '{usuario}' não encontrado."

        sugestoes = {}
        amigos_diretos = set(self.grafo.neighbors(usuario))
        amigos_diretos.add(usuario) # Inclui o próprio usuário para exclusão

        # Itera sobre os amigos diretos
        for amigo in self.grafo.neighbors(usuario):
            # Itera sobre os amigos dos amigos
            for amigo_do_amigo in self.grafo.neighbors(amigo):
                # Verifica se o amigo do amigo não é o próprio usuário nem um amigo direto
                if amigo_do_amigo not in amigos_diretos:
                    sugestoes[amigo_do_amigo] = sugestoes.get(amigo_do_amigo, 0) + 1

        # Ordena as sugestões pelo número de amigos em comum (influência)
        sugestoes_ordenadas = sorted(sugestoes.items(), key=lambda item: item[1], reverse=True)

        return sugestoes_ordenadas

    # --- Extra: Medir o grau de influência de cada usuário ---

    def medir_influencia(self):
        """
        Mede o grau de influência de cada usuário (número de conexões).
        Retorna um dicionário onde a chave é o usuário e o valor é o grau de influência.
        """
        # O grau de um nó em um grafo não-direcionado é o número de conexões.
        # NetworkX fornece a função degree para isso.
        return dict(self.grafo.degree())

    # --- Extra: Detectar comunidades ou grupos de usuários ---

    def detectar_comunidades(self):
        """
        Detecta comunidades ou grupos de usuários usando o algoritmo de Louvain.
        Retorna um dicionário onde a chave é o usuário e o valor é o ID da comunidade.
        """
        # Certifica-se de que o grafo não está vazio
        if not self.grafo.nodes:
            return "Erro: O grafo está vazio."

        # O algoritmo de Louvain retorna um dicionário de partições (nó: comunidade_id)
        particao = community_louvain.best_partition(self.grafo)
        
        # Opcionalmente, podemos retornar a modularidade da partição
        modularidade = community_louvain.modularity(particao, self.grafo)
        
        return particao, modularidade

    # Métodos de análise serão adicionados nas próximas fases...

if __name__ == '__main__':
    # Exemplo de uso para testes
    rede = GrafoSocial(ponderado=False)

    print("--- Teste de Gerenciamento Básico ---")
    print(rede.adicionar_usuario("Alice"))
    print(rede.adicionar_usuario("Bob"))
    print(rede.adicionar_usuario("Charlie"))
    print(rede.adicionar_usuario("David"))
    print(rede.adicionar_usuario("Eve"))

    print(rede.adicionar_conexao("Alice", "Bob"))
    print(rede.adicionar_conexao("Alice", "Charlie"))
    print(rede.adicionar_conexao("Bob", "David"))
    print(rede.adicionar_conexao("Charlie", "Eve"))
    print(rede.adicionar_conexao("David", "Eve"))

    print(f"\nNós no grafo: {list(rede.grafo.nodes)}")
    print(f"Arestas no grafo: {list(rede.grafo.edges)}")

    print(rede.remover_conexao("Alice", "Bob"))
    print(rede.remover_usuario("Eve"))

    print(f"\nNós após remoção: {list(rede.grafo.nodes)}")
    print(f"Arestas após remoção: {list(rede.grafo.edges)}")

    # --- Teste de Consulta e Verificação ---
    print("\n--- Teste de Consulta e Verificação ---")
    # Re-adicionando conexões para teste
    rede.adicionar_usuario("Eve")
    rede.adicionar_conexao("Alice", "Bob")
    rede.adicionar_conexao("Charlie", "Eve")
    rede.adicionar_conexao("David", "Eve")

    print(f"Amigos de Alice: {rede.consultar_amigos('Alice')}")
    print(f"Amigos de Bob: {rede.consultar_amigos('Bob')}")
    print(f"Amigos de um usuário inexistente: {rede.consultar_amigos('Zeca')}")

    print(f"Conexão Alice-Bob: {rede.verificar_conexao('Alice', 'Bob')}")
    print(f"Conexão Alice-David: {rede.verificar_conexao('Alice', 'David')}")
    print(f"Conexão entre usuários inexistentes: {rede.verificar_conexao('Zeca', 'Bob')}")

    # --- Teste de Sugestão de Conexões ---
    print("\n--- Teste de Sugestão de Conexões ---")
    # Grafo atual:
    # Alice -> Bob, Charlie
    # Bob -> Alice, David
    # Charlie -> Alice, Eve
    # David -> Bob, Eve
    # Eve -> Charlie, David

    print(f"Sugestões para Alice: {rede.sugerir_conexoes('Alice')}")
    # Esperado: David (via Bob), Eve (via Charlie)
    print(f"Sugestões para Bob: {rede.sugerir_conexoes('Bob')}")
    # Esperado: Charlie (via Alice), Eve (via David)
    print(f"Sugestões para um usuário inexistente: {rede.sugerir_conexoes('Zeca')}")

    # --- Teste de Extras (Influência e Comunidades) ---
    print("\n--- Teste de Extras (Influência e Comunidades) ---")

    # Adicionando mais usuários e conexões para criar uma estrutura de comunidade mais clara
    rede.adicionar_usuario("Felipe")
    rede.adicionar_usuario("Gabi")
    rede.adicionar_usuario("Helena")
    rede.adicionar_usuario("Igor")

    # Comunidade 1: Alice, Bob, Charlie, David
    rede.adicionar_conexao("Alice", "David")
    rede.adicionar_conexao("Bob", "Charlie")

    # Comunidade 2: Felipe, Gabi, Helena, Igor
    rede.adicionar_conexao("Felipe", "Gabi")
    rede.adicionar_conexao("Felipe", "Helena")
    rede.adicionar_conexao("Gabi", "Igor")
    rede.adicionar_conexao("Helena", "Igor")

    # Conexão de ponte entre as comunidades
    rede.adicionar_conexao("Alice", "Felipe")

    # Medir Influência
    influencia = rede.medir_influencia()
    print("\nGrau de Influência (Número de Conexões):")
    for usuario, grau in sorted(influencia.items(), key=lambda item: item[1], reverse=True):
        print(f"- {usuario}: {grau}")

    # Detectar Comunidades
    particao, modularidade = rede.detectar_comunidades()
    print(f"\nComunidades Detectadas (Modularidade: {modularidade:.4f}):")
    
    # Agrupar usuários por comunidade
    comunidades = {}
    for usuario, id_comunidade in particao.items():
        if id_comunidade not in comunidades:
            comunidades[id_comunidade] = []
        comunidades[id_comunidade].append(usuario)

    for id_comunidade, membros in comunidades.items():
        print(f"- Comunidade {id_comunidade}: {', '.join(membros)}")
