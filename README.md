***Integrantes do Grupo:***
- Guilherme Morais **RM564198**
- Maria Fernanda Garavelli **RM562686**
- Rogério Deligi **RM561942**

O sistema Mini-CRM foi criado com base na Programação Orientada a Objetos, utilizando classes, métodos e atributos para estruturar um modelo simples de gerenciamento de clientes e vendedores.
A classe principal, chamada Pessoa, representa o molde básico de qualquer indivíduo do sistema, armazenando informações como nome e e-mail. A partir dela, surgem as classes Cliente e Vendedor,
que herdam suas características e adicionam atributos e comportamentos específicos, demonstrando o uso de herança.

A classe Cliente é responsável por armazenar dados de contato, como telefone, histórico de compras e interações realizadas. Nela, há métodos que permitem registrar interações, adicionar novas compras,
calcular o total gasto e exibir informações completas sobre o cliente. Já a classe Vendedor inclui um identificador próprio e uma lista de clientes atendidos, com métodos que permitem cadastrar novos 
clientes e listar os já existentes. Ambas as classes utilizam polimorfismo, pois reescrevem o método “exibir_informacoes” da classe base para apresentar dados personalizados de acordo com o tipo de pessoa.

Por fim, a classe CRM centraliza e organiza todo o sistema, sendo responsável por armazenar e gerenciar as listas de clientes e vendedores. Ela permite cadastrar novos usuários, 
buscar clientes pelo nome e gerar relatórios gerais com as informações registradas. Essa estrutura orientada a objetos torna o sistema mais organizado, reutilizável e fácil de manter, 
além de aproximar o código de uma representação fiel do mundo real, em que pessoas, clientes e vendedores interagem de forma integrada dentro de um mesmo ambiente de gestão.
