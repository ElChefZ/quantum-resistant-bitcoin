# Bitcoin e computadores quânticos: guia em linguagem simples

13 de dezembro de 2026 · ElChefZ

*Este guia explica, sem exigir conhecimento técnico, do que trata o estudo "Toward a Quantum-Resistant Bitcoin Architecture" (versão 2.8). É um ponto de partida e não substitui o texto completo, que está em inglês.*

## Em resumo

- **A ameaça é real, mas ainda não chegou.** Um computador quântico grande o suficiente poderia falsificar as assinaturas digitais que protegem o bitcoin. Nenhuma máquina atual chega perto, e o estudo não arrisca uma data.
- **Uma segunda ameaça, ainda não confirmada, apareceu em dezembro de 2026.** Relatos descreveram um ataque ao mesmo tipo de criptografia que não precisaria de nenhum computador quântico. Nenhum artigo foi publicado e nenhum ataque à curva do Bitcoin foi demonstrado, mas as empresas que mantêm o sistema de certificados da web começaram a trocar suas chaves em poucos dias.
- **A mineração não é o ponto fraco.** A mineração e as funções de hash do Bitcoin resistiriam; o que ficaria vulnerável são as assinaturas que provam quem é dono das moedas.
- **Nem todas as moedas estão igualmente expostas.** Uma moeda fica mais fácil de atacar quando a chave pública do dono já apareceu na blockchain. As estimativas indicam que cerca de 30% de todos os bitcoins estão nessa situação, boa parte por reuso de endereço.
- **Existe um caminho, e ele custa espaço no bloco.** O estudo propõe esconder as chaves, adicionar assinaturas que computadores quânticos não conseguem quebrar e planejar a migração. As novas assinaturas são maiores, então cada bloco comportaria menos transações.
- **O motivo para começar agora é o tempo, não o pânico.** As atualizações anteriores do Bitcoin levaram anos para serem projetadas e ativadas, e uma migração desse tamanho provavelmente levaria mais.

## Qual é o problema

Toda carteira de bitcoin tem dois números ligados entre si. A **chave privada** é secreta e funciona como a única chave de um cadeado. A **chave pública** é derivada dela e funciona como o próprio cadeado: qualquer um pode vê-la e conferir que uma transação foi mesmo "aberta" pelo dono. Essa conferência é a **assinatura digital**.

Com computadores comuns, fazer o caminho de volta, do cadeado até a chave, é praticamente impossível: levaria muito mais tempo do que a idade do universo. Um **computador quântico** poderoso o bastante, usando um método chamado algoritmo de Shor, conseguiria. Quem recupera uma chave privada pode movimentar as moedas que ela protege.

Outras partes do Bitcoin são bem menos afetadas. A mineração e as funções de hash que ligam os blocos só ficam um pouco mais fracas diante de computadores quânticos, e o estudo não as considera o problema urgente. O ponto fraco são as assinaturas.

## Quão perto estão os computadores quânticos

Computadores quânticos são medidos em **qubits**. Os qubits de hoje erram com frequência, então vários qubits físicos são agrupados para formar um **qubit lógico** confiável.

| | O que é preciso | Onde estávamos em 2026 |
| --- | --- | --- |
| Qubits lógicos | Menos de 1.450 para quebrar uma chave do Bitcoin | Cerca de 70 nas maiores demonstrações públicas |
| Qubits físicos | Menos de 500 mil | Nenhuma máquina nessa escala com a taxa de erro necessária |
| Tempo para quebrar uma chave | Minutos, quando essa máquina existir | Impossível hoje |

A exigência vem de uma estimativa de 2026 feita por pesquisadores do Google e coautores. O circuito exato não foi publicado; os autores o respaldaram com uma prova criptográfica. As exigências caíram muito na última década com métodos melhores, e o hardware continua avançando, mas a distância ainda é grande. O estudo, de propósito, não tenta adivinhar quando ela vai se fechar.

## Um segundo tipo de ameaça

No início de dezembro de 2026, vários relatos descreveram uma fraqueza na criptografia de curvas elípticas, a matemática em que as assinaturas do Bitcoin se apóiam, que não precisaria de computador quântico. O custo relatado foi de centenas de milhões a bilhões de dólares, o que o colocaria ao alcance de um Estado e fora do alcance de atacantes comuns. Nenhum artigo foi publicado, nenhuma curva foi nomeada e nenhum ataque à curva do Bitcoin foi demonstrado. O estudo registra isso como relatado, não como estabelecido.

O que veio depois é informativo por si só. As empresas por trás do sistema de certificados da web não esperaram. A Cloudflare começou a trocar as chaves de mais de cem milhões de certificados, e os navegadores e o Windows marcaram datas no início de 2027 para deixar de confiar nas antigas. A substituição é uma curva comum maior, não uma resistente a computadores quânticos, porque assinaturas resistentes ainda não podem ser usadas naquele sistema. O Bitcoin enfrenta o mesmo dilema.

## Meu bitcoin está em risco?

Depende de a sua chave pública já estar visível ou não. A maioria dos endereços mostra só uma impressão digital (um hash) da chave, e a chave em si só aparece na blockchain quando você gasta a partir daquele endereço. Isso cria duas situações:

- **Chave já visível ("em repouso").** O formato de endereço mais antigo, moedas paradas em endereços que já foram usados para gastar (reuso de endereço) e endereços Taproot (que começam com bc1p) mostram a chave. Um atacante com computador quântico poderia trabalhar nelas sem pressa.
- **Chave revelada ao gastar ("no gasto").** Quando você envia uma transação, sua chave fica pública durante os poucos minutos até ela ser confirmada em um bloco. Uma máquina futura rápida o suficiente poderia tentar forjar uma transação concorrente nessa janela. Esconder chaves não resolve isso; só assinaturas novas resolvem.

As estimativas disponíveis indicam que cerca de **30% de todos os bitcoins** estão atrás de chaves já visíveis. Os estudos contam de formas diferentes: alguns incluem só o formato mais antigo (cerca de 1,6 milhão de BTC), outros incluem endereços reutilizados (cerca de 6 milhões de BTC). O reuso sozinho responde por uma grande parte, e essa parte pode ser reduzida com hábitos melhores, sem mudar nada no Bitcoin.

**O que você pode fazer hoje:** não há motivo para pânico. Use uma carteira que gere um endereço novo para cada pagamento recebido, evite mandar moedas de volta para um endereço do qual você já gastou e mantenha o software da carteira atualizado. Quando a rede adotar endereços resistentes a computadores quânticos, mover as moedas para eles será a principal proteção.

## O que o estudo propõe

**Por que não simplesmente aumentar o cadeado?** É a ideia óbvia, e o estudo a examina primeiro. Contra um computador quântico ela falha: mover o Bitcoin para uma curva de 384 bits em vez de 256 aumentaria a exigência em apenas cerca de 1,5 vez em qubits, um passo pequeno e não uma barreira. Ainda assim, uma curva maior vale alguma coisa, por outro motivo. Ela preserva recursos de que as novas assinaturas resistentes abrem mão, e amplia a margem contra os ataques clássicos relatados em dezembro de 2026. O estudo a trata como uma ponte opcional durante a transição, nunca como a resposta.

Em vez disso, o estudo separa três tarefas que pedem ferramentas diferentes:

| Tarefa | O que significa na prática | Situação |
| --- | --- | --- |
| 1. Esconder as chaves | Um novo tipo de endereço (proposta BIP-360, "P2MR") que mantém a chave pública fora de vista até a moeda ser gasta | Proposta, não ativada |
| 2. Assinar de forma segura contra computadores quânticos | Novos tipos de assinatura que computadores quânticos não conseguem falsificar. O estudo prefere **assinaturas baseadas em hash**, feitas com os mesmos blocos básicos em que o Bitcoin já confia | Propostas em pesquisa |
| 3. Planejar a transição | As carteiras podem exigir a assinatura antiga e a nova durante a transição e manter caminhos de gasto reserva, e a comunidade precisa decidir o que acontece com moedas que nunca forem movidas | Decisão aberta da comunidade |

A terceira tarefa inclui a pergunta mais difícil: o que fazer com moedas cujos donos nunca atualizarem, inclusive moedas antigas que podem estar perdidas. As opções vão de não fazer nada, a limitar a velocidade com que essas moedas podem ser gastas, até congelá-las depois de um prazo longo, com uma forma de os donos reais provarem a posse. O estudo apresenta essas opções e seus prós e contras; não decide pela comunidade.

**Outros seguem a mesma linha.** Em dezembro de 2026, um grupo de contribuidores do Bitcoin Core publicou, para discussão, um projeto que vai na mesma direção: chaves escondidas, com assinaturas baseadas em hash (SHRINCS) como proteção contra computadores quânticos. Ainda é uma discussão, não um código pronto.

## O custo: espaço no bloco

Assinaturas seguras contra computadores quânticos são muito maiores que as de hoje. Um bloco do Bitcoin tem um limite fixo de tamanho, então transações maiores significam menos transações por bloco e, quando a demanda está alta, taxas maiores.

| Tipo de gasto | Tamanho comparado ao de hoje | Transações simples por bloco |
| --- | --- | --- |
| Hoje (Taproot) | 1× | cerca de 6.500 |
| Opção segura mais compacta estudada | cerca de 1,9× | cerca de 3.400 |
| Opção baseada em hash preferida pelo estudo | cerca de 6× | cerca de 1.100 |
| Maior opção baseada em hash padronizada | cerca de 14× | cerca de 470 |

A opção mais compacta exige que a carteira controle com cuidado quantas vezes cada chave foi usada; um erro, como restaurar um backup antigo, poderia permitir que um atacante falsificasse assinaturas. O estudo trata isso como um risco a ser testado antes do uso em larga escala.

## Por que começar agora

O Bitcoin muda devagar de propósito: mudanças de regra precisam de amplo acordo entre desenvolvedores, operadores de nós, mineradores e usuários. As duas últimas grandes atualizações mostram o ritmo. No Taproot, passaram cerca de 13 meses entre o código final e a ativação, em novembro de 2021, depois de anos de trabalho de projeto, e as pessoas continuaram adotando o novo tipo de endereço por anos. Uma atualização quântica soma duas etapas que nenhuma das anteriores teve: escolher um novo esquema de assinatura e mover milhões de moedas existentes. Um dos coautores da proposta BIP-360 estimou cerca de sete anos para a atualização completa.

Chaves que já estão visíveis continuam visíveis. Se o trabalho só começar quando uma máquina capaz for anunciada, essas moedas ficariam expostas durante toda a migração.

## O que o estudo não afirma

- Não prevê quando existirá um computador quântico capaz.
- Não é recomendação de investimento e não diz se é para comprar, manter ou vender.
- As propostas discutidas são rascunhos e pesquisa, não regras ativadas, e nenhuma tem data de ativação.
- Não fez experimentos nem benchmarks próprios; os números vêm das fontes citadas e de um modelo pequeno e reproduzível incluído no apêndice.
- Não trata o ataque clássico relatado em dezembro de 2026 como estabelecido; trata-o como uma possibilidade que encurtaria o prazo sem mudar quais assinaturas sobrevivem.

## Glossário

| Termo | Significado simples |
| --- | --- |
| Chave privada | O segredo que permite gastar suas moedas |
| Chave pública | Derivada da chave privada; permite que outros confiram suas assinaturas |
| Assinatura digital | Prova, anexada à transação, de que o dono a aprovou |
| Hash | Uma impressão digital curta de um dado; fácil de calcular, praticamente impossível de reverter |
| Reuso de endereço | Receber em um endereço do qual você já gastou, o que deixa a chave visível |
| Qubit / qubit lógico | A unidade básica de um computador quântico / um grupo de qubits físicos com correção de erro |
| Soft fork | Uma mudança compatível nas regras do Bitcoin, adotada pela rede |
| BIP | Bitcoin Improvement Proposal, o formato usado para propor mudanças |
| Espaço no bloco | O espaço limitado de cada bloco; transações maiores ocupam mais |

## Como ler o estudo completo

O estudo completo é técnico e está em inglês, mas segue a mesma ordem deste guia:

| Se você quer saber | Leia |
| --- | --- |
| Um resumo da tese em uma página | Página 2, "Thesis at a glance" |
| Como o estudo classifica as evidências e os termos principais | Seção 1 |
| Do que um computador quântico precisaria, os ataques clássicos relatados e para que uma curva maior serve de fato | Seção 2 |
| Quantas moedas estão expostas e por que as estimativas diferem | Seção 3 |
| Quais assinaturas seguras existem e seus prós e contras | Seção 4 |
| A arquitetura proposta | Seção 5 |
| O custo em espaço no bloco | Seção 6 |
| Prazos e opções para moedas que nunca forem movidas | Seção 7 |
| Riscos, perguntas em aberto e a pesquisa que ainda falta | Seção 8 |
| O que mudou entre as versões | Seção 9 |

Toda afirmação importante do estudo está ligada à sua fonte na tabela de referências no final.
