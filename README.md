# Projeto Integração de Cidade

Este projeto realiza a extração e integração de módulos urbanos utilizando Python, dbt e boas práticas de modelagem de dados.

# Documentação do Sistema (UML)

Para garantir a escalabilidade do projeto, toda a arquitetura foi desenhada seguindo os padrões UML.

# Diagrama de Classe e Pacotes
> Estrutura lógica e organização dos módulos.
![Classe](./documentacao/class_diagram.png)
![Pacotes](./documentacao/package_diagram.png)

# Arquitetura Física e Fluxo
> Como os componentes se comunicam e a ordem de execução.
![Componentes](./documentacao/component_diagram.png)
![Sequencia](./documentacao/sequence_diagram.png)

# Como executar
1. Execute o extrator: `python extrator_modulo.py`
2. Rode o dbt: `dbt run`