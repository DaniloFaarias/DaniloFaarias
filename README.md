<p align="center">
<img src="assets/banner.svg" width="846" alt="Danilo Farias. Sistemas, automação e IA, a caminho do pentest. Ao lado, uma rede liga logística, Python, SQL, IA, Linux, redes e pentest.">
</p>

## <img src="assets/selo-01.svg" height="26" align="absmiddle" alt=""> Perfil

Trabalho com **sistemas e automação** dentro da logística. Entrei como aprendiz na expedição e hoje desenvolvo ferramentas internas em **Python** e **SQL** para a mesma operação que aprendi na prática. Isso me ajuda a entender o problema antes de escrever o código.

Fora do trabalho, construo aplicações com **inteligência artificial** e estudo **cibersegurança**, com o objetivo de atuar com **pentest**.

| Em resumo | |
|---|---|
| **Atuação** | Sistemas, automação e dados para logística |
| **IA** | Aplicações com modelos locais e desenvolvimento com agentes |
| **Formação** | Análise e Desenvolvimento de Sistemas, Universidade Cruzeiro do Sul |
| **Estudando** | Redes, pela Cisco |
| **Objetivo** | Pentest de aplicações web e APIs |
| **Onde** | São Paulo, Brasil |

## <img src="assets/selo-02.svg" height="26" align="absmiddle" alt=""> Experiência

### Mash

**Analista de Logística Pleno** · na empresa desde março de 2022, onde entrei como aprendiz

- **Hub interno de etiquetas e grades:** idealizei e desenvolvo o sistema, com backend em Python, interface em HTML e JavaScript, consultas SQL e geração automática de arquivos.
- **Regras de negócio no código:** o cálculo de grades, quantidades, referências, cores e capacidade por caixa substituiu etapas de digitação e conferência manual.
- **Impressão centralizada:** o sistema monitora os arquivos e aciona o BarTender por uma única estação, sem precisar de novas licenças para os demais usuários.
- **Dados e rotinas:** automações com Python, SQL e Excel com macros para tratar dados, analisar a operação e reportar o faturamento diário.
- **ERP e WMS:** uso o Linx ERP e o WMS Alcis em PCP, MRP, estoque, pedidos e expedição.

<details>
<summary><b>Trajetória completa</b></summary>

- **Analista de Logística Pleno:** outubro de 2025 até hoje
- **Analista de Logística Júnior:** maio de 2024 a outubro de 2025
- **Assistente administrativo:** junho de 2023 a maio de 2024
- **Auxiliar administrativo, aprendiz:** março de 2022 a junho de 2023

</details>

## <img src="assets/selo-03.svg" height="26" align="absmiddle" alt=""> O que faço

**Automação de processos**
- Ferramentas internas em Python para tarefas repetitivas
- Monitoramento de pastas, processamento de arquivos e impressão automática
- Macros em Excel para rotinas da operação

**Dados e SQL**
- Consultas para pedidos, estoque, prazos e volumes
- Tratamento e conferência de dados
- Relatórios operacionais e de faturamento

**Sistemas de logística**
- Regras de grade, caixa e volume por pedido
- Etiquetas com código de barras e impressão térmica
- Fluxos de PCP, MRP, estoque, separação e expedição

**Desenvolvimento com segurança**
- Consultas com parâmetros, contra SQL injection
- Acesso mínimo ao banco de dados
- Testes automáticos nos meus projetos

## <img src="assets/selo-04.svg" height="26" align="absmiddle" alt=""> Inteligência artificial

Uso IA de dois jeitos: **dentro das aplicações** que construo e **como parte da equipe** que me ajuda a construir.

**IA dentro do produto**
- No [Kairos](https://github.com/DaniloFaarias/kairos), a fala vira texto, modelos de linguagem interpretam o pedido e modelos de visão olham os quadros do vídeo
- Tudo roda no próprio computador, com Whisper, Ollama e Piper, sem mandar a gravação para um serviço de IA

**Desenvolvimento com agentes**
- A ideia, as regras e as decisões são minhas; os agentes me ajudam a planejar, programar, testar e revisar
- Trabalho com o Claude Code e o Codex, inclusive com um revisando o que o outro fez
- Nada é dado como pronto só porque a IA disse: peço testes, medições e uma prévia antes de publicar

**Cérebro, minha memória compartilhada entre IAs**
- Um cofre de notas em Markdown no meu PC, que também abro no Obsidian
- Guarda decisões, aprendizados e o estado de cada projeto, para qualquer IA continuar de onde a outra parou
- Tem regras do que registrar, do que nunca guardar, como senhas e dados pessoais, e do que só pode ser feito com a minha autorização

## <img src="assets/selo-05.svg" height="26" align="absmiddle" alt=""> Projetos

### [Spool](https://github.com/DaniloFaarias/spool)

**Controle de expedição e etiquetas para logística.** Cada cliente pede uma etiqueta diferente, e o erro vira retrabalho ou carga recusada. O Spool monta os volumes do pedido, barra o que está errado e imprime a etiqueta certa.

<a href="https://danilofaarias.github.io/spool/"><img src="https://raw.githubusercontent.com/DaniloFaarias/spool/main/docs/img/gif/expedicao.gif" width="640" alt="Spool: pedidos digitados, volumes montados e etiquetas impressas"></a>

- **Expedição:** identifica o cliente pelo número do pedido e confere os itens antes de imprimir
- **Reposição:** guarda o histórico e reimprime só o volume que falta
- **Editor de etiqueta:** arrasta textos, códigos de barras e QR, e importa ZPL pronto
- **Por dentro:** núcleo só com a biblioteca padrão do Python, 258 testes automáticos e banco só para leitura

`Python` · `SQL` · `ZPL` · `HTML` · [Ver o site](https://danilofaarias.github.io/spool/) · [Ver o código](https://github.com/DaniloFaarias/spool)

### [Kairos](https://github.com/DaniloFaarias/kairos)

**Editor automático de vídeos, feito em Rust.** Você solta a gravação e ele tira as pausas, enquadra, legenda e acerta o som, com IA rodando no próprio computador.

<a href="https://danilofaarias.github.io/kairos/"><img src="https://raw.githubusercontent.com/DaniloFaarias/kairos/main/docs/img/kairos.gif" width="640" alt="Kairos: as pausas saem da gravação e o vídeo vira vertical, com legenda e título"></a>

- **Corte pela fala:** transcreve com o tempo de cada palavra e escolhe o trecho
- **Mudança por escrito:** você pede um ajuste em texto e revisa antes de publicar
- **Resultado medido:** 70 segundos de gravação viraram um short de 25 segundos em menos de 30 segundos, num PC com RTX 4060
- **Como foi feito:** a ideia, a lógica e as decisões são minhas; o código em Rust é escrito com agentes de IA
- **Por dentro:** feito sobre o editor aberto [FilmCraft](https://github.com/storytold/filmcraft), com whisper.cpp, FFmpeg, Piper e Ollama

`Rust` · `IA local` · `beta fechado` · [Testar na página](https://danilofaarias.github.io/kairos/) · [Ver a apresentação](https://github.com/DaniloFaarias/kairos)

## <img src="assets/selo-06.svg" height="26" align="absmiddle" alt=""> Linguagens e ferramentas

<p><img src="assets/niveis/python.svg" width="202" alt="Python: intermediário"> <img src="assets/niveis/sql.svg" width="202" alt="SQL: intermediário"> <img src="assets/niveis/javascript.svg" width="202" alt="JavaScript: básico"> <img src="assets/niveis/html.svg" width="202" alt="HTML: básico"></p>

**Inteligência artificial**

<p><img src="assets/chips/claude-code.svg" height="34" alt="Claude Code"> <img src="assets/chips/codex.svg" height="34" alt="Codex"> <img src="assets/chips/ollama.svg" height="34" alt="Ollama"> <img src="assets/chips/whisper.svg" height="34" alt="Whisper"> <img src="assets/chips/obsidian.svg" height="34" alt="Obsidian"></p>

**No trabalho**

<p><img src="assets/chips/excel-vba.svg" height="34" alt="Excel + VBA"> <img src="assets/chips/linx-erp.svg" height="34" alt="Linx ERP"> <img src="assets/chips/wms-alcis.svg" height="34" alt="WMS Alcis"></p>

**Nos projetos e no dia a dia**

<p><img src="assets/chips/zpl.svg" height="34" alt="ZPL"> <img src="assets/chips/linux.svg" height="34" alt="Linux"> <img src="assets/chips/git-github.svg" height="34" alt="Git + GitHub"></p>

**Estudando**

<p><img src="assets/chips/redes.svg" height="34" alt="Redes"></p>

## <img src="assets/selo-07.svg" height="26" align="absmiddle" alt=""> Cibersegurança

Meu objetivo é trabalhar com **pentest de aplicações web e APIs**. Já desenvolvo sistemas com banco de dados e regras de negócio, e quero aprender a encontrar onde eles quebram. Antes da parte ofensiva, vou passar por todos os fundamentos.

### O que já aplico como desenvolvedor

- **SQL injection:** parâmetros separados do texto da consulta
- **Credenciais e consultas cifradas:** usuário, senha e as consultas ao ERP não ficam em texto aberto no disco
- **Backup cifrado:** cópia de segurança protegida por senha
- **Menor privilégio:** acesso só para leitura quando o sistema não precisa gravar
- **Validação:** consultas conferidas antes de rodar

A proteção das consultas e o acesso só para leitura estão [explicados e com o código aberto no Spool](https://github.com/DaniloFaarias/spool#segurança).

### Minha trilha

| Etapa | O que envolve |
|---|---|
| **1. Redes**<br>estudando agora, pela Cisco | TCP/IP, DNS, HTTP, portas, sub-redes, VLAN, firewall e VPN |
| **2. Linux**<br>já tenho base, vou aprofundar | Permissões, processos, serviços, SSH, Bash e logs |
| **3. Fundamentos de segurança**<br>a seguir | Ameaças, vulnerabilidades, controles, logs e resposta a incidentes |
| **4. Segurança web**<br>a seguir | Autenticação, sessão, controle de acesso, IDOR, injeção, XSS e falhas de lógica |
| **5. Segurança de APIs**<br>a seguir | Descoberta de endpoints, autorização, BOLA e superfície de ataque |
| **6. Pentest**<br>objetivo | Reconhecimento, enumeração, exploração, escalonamento de privilégios e relatório |

### Ferramentas que vou aprender no caminho

<p><img src="assets/chips/wireshark.svg" height="34" alt="Wireshark"> <img src="assets/chips/nmap.svg" height="34" alt="Nmap"> <img src="assets/chips/burp-suite.svg" height="34" alt="Burp Suite"> <img src="assets/chips/owasp-zap.svg" height="34" alt="OWASP ZAP"> <img src="assets/chips/ffuf.svg" height="34" alt="ffuf"> <img src="assets/chips/sqlmap.svg" height="34" alt="SQLMap"> <img src="assets/chips/nuclei.svg" height="34" alt="Nuclei"> <img src="assets/chips/wazuh.svg" height="34" alt="Wazuh"></p>

### O que quero construir

- **Analisador de logs em Python:** apontar tentativas repetidas de login, IPs e horários fora do padrão
- **Monitor de rede:** coletar e analisar o tráfego do meu próprio laboratório
- **Laboratório documentado:** máquinas Windows e Linux, com os estudos registrados aqui no GitHub

<sub>A trilha pode mudar com o estudo. Testes, só em laboratório próprio ou com autorização.</sub>

## <img src="assets/selo-08.svg" height="26" align="absmiddle" alt=""> Números

<p align="center">
<img src="https://raw.githubusercontent.com/DaniloFaarias/DaniloFaarias/numeros/atividade.svg" width="416" alt="Contribuições nos últimos 12 meses e repositórios próprios"> <img src="https://raw.githubusercontent.com/DaniloFaarias/DaniloFaarias/numeros/linguagens.svg" width="416" alt="Linguagens do código público">
</p>

<sub>Atualizados todo dia por um [script deste repositório](ferramentas/numeros.py).</sub>

## <img src="assets/selo-09.svg" height="26" align="absmiddle" alt=""> Contato

Quer conversar sobre automação, IA, sistemas, segurança ou uma vaga? **[Me chame no LinkedIn](https://www.linkedin.com/in/danilo-farias-borges)**.

<sub>Símbolos de marcas: [Simple Icons](https://simpleicons.org). As marcas pertencem aos seus donos.</sub>
