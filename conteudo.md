# Conteúdo do site — MFV Advocacia

> **Papel deste arquivo** (roteiro, etapa 6): responde **O QUE será comunicado**.
> Traz o texto de cada página e seção, **os CTAs** (botões e links de ação) e a origem de cada fato, na ordem das seções de [mapa-site.md](mapa-site.md).
> Regras da atividade: nada de Lorem Ipsum e **nenhum fato inventado**. Fatos conferidos em 06/11/2026; textos da Home atualizados em 11/11/2026 para refletir o trilho cinematográfico. Em 30/11/2026 entraram o vídeo da Home e as fotos dos topos, gerados com IA a partir das fotos reais (seção "Mídia e direitos"). No mesmo dia, o ciclo 9 da [auditoria.md](auditoria.md) pôs os sócios com a inscrição na OAB no rodapé e trocou dois títulos da Home que repetiam as manchetes do trilho.
> Há um teste (`backend/tests/test_roteiro_md.py`) que compara títulos, botões e rótulos das quatro páginas com este arquivo.

## Fontes

| Sigla | Fonte |
|---|---|
| **SO** | Site oficial do escritório: <https://mfv.adv.br/> (páginas, imagens e vídeos) |
| **CNPJ** | Cadastro público de CNPJ 22.233.391/0001-27 (Casa dos Dados, Econodata) |
| **OAB** | Diário Eletrônico da OAB (21/10/2021) e Diário da Justiça da Paraíba (25/03/2019 e 31/03/2025), que listam os números de inscrição |
| **GM** | Google Maps, ficha "Melo Fernandes e Vasconcelos Advocacia" |

## Elementos comuns a todas as páginas

| Elemento | Texto | CTA / destino | Fonte |
|---|---|---|---|
| Menu | Início · Áreas de atuação · O escritório · Artigos · Contato | Cada item leva à sua página | Projeto |
| Botão do cabeçalho | WhatsApp | Abre o WhatsApp do escritório. No celular fica ao lado do botão Menu, fora do menu | SO |
| Botão do menu no celular | Menu / Fechar | Abre e fecha o menu | Projeto |
| Rodapé: títulos | Páginas · Contato · Mais | | Projeto |
| Rodapé: dados | Melo Fernandes & Vasconcelos - Advogados Associados · CNPJ 22.233.391/0001-27 · Rua Lafaiete Píres Ferreira, nº 35, Centro — Sousa/PB, CEP 58800-510 · +55 (83) 98122-9292 · contato@mfv.adv.br · segunda a sexta-feira, das 07h30 às 12h00 e das 13h30 às 18h00 | Telefone abre o WhatsApp; e-mail abre o programa de e-mail | SO; CNPJ |
| Rodapé: sócios | Dra. Bárbara de Melo Fernandes Vasconcelos, OAB/PB 19.571 · Dr. Higor Vasconcelos de Almeida, OAB/PB 19.503 | Em todas as páginas: o Código de Ética e Disciplina da OAB (art. 44) pede o nome e o número de inscrição na OAB na publicidade do advogado | CNPJ; OAB |
| Rodapé: links | Instagram @mfvadvogados · Facebook · Termos de uso · Privacidade · Área restrita da equipe | Redes abrem em outra aba | SO |
| Rodapé: aviso | Projeto acadêmico de redesign, feito a partir de informações públicas. Não é o site oficial do escritório: o site oficial é mfv.adv.br. · Marca, fotos e vídeos pertencem ao escritório. Este site informa e não promete resultados, conforme o Código de Ética e Disciplina da OAB. | Link para mfv.adv.br | Projeto |

## 1. Início (`/`)

| Seção | Texto no site | Fonte |
|---|---|---|
| Abertura (tela de carregamento, só na primeira página da aba) | Melo Fernandes & Vasconcelos · Sousa, Paraíba · 2015 · Rua Lafaiete Píres Ferreira, 35 · Centro · Sousa/PB · logotipo dourado | SO; GM |
| Trilho, ato 1: título | Melo Fernandes & Vasconcelos | SO |
| Trilho, ato 1: subtítulo | Advocacia próxima para empresas e pessoas de Sousa e região, desde 2015. (A2: era "Advocacia em Sousa, Paraíba, desde 2015."; motivo em "Revisão da Avaliação 2", abaixo) | SO (instalado em 2015 em Sousa; atende empresas e pessoas físicas) |
| Trilho, ato 1: CTAs | **Falar pelo WhatsApp** (abre o WhatsApp) · **Conhecer o escritório** (vai a O escritório) | Projeto |
| Trilho: vídeo | O letreiro da fachada ao anoitecer, numa aproximação lenta até o monograma dourado. O vídeo não toca sozinho: avança e volta com a rolagem, sem som. | Gerado com IA a partir da foto da fachada do SO (`estrutura.png`); prompts em `docs/midia-ia/prompts.md` |
| Trilho, ato 2: manchete 1 | Rótulo **Empresas** · título **Para cada fase do seu negócio.** · Assessoria jurídica contínua ou pontual, do contrato ao contencioso, para empresas de Sousa e região. | SO ("empresas em diferentes estágios do negócio", consultivo e contencioso); público-alvo do [briefing.md](briefing.md) |
| Trilho, ato 2: manchete 2 | Rótulo **Pessoas** · título **Um caminho para o seu caso.** · Trabalho, consumo, família, saúde ou previdência: o escritório orienta e, quando preciso, atua na Justiça. | SO (áreas Trabalhista, Consumidor, Família, Saúde e Previdenciário; "do consultivo ao contencioso") |
| Trilho, ato 2: manchete 3 | Rótulo **Atendimento** · título **Perto de você, em Sousa.** · Rua Lafaiete Píres Ferreira, 35, Centro. Presencial ou por telefone, de segunda a sexta-feira, das 07h30 às 12h00 e das 13h30 às 18h00. | SO; GM confirma endereço e abertura |
| Trilho, ato 2: CTA | Seta em círculo **Falar pelo WhatsApp** | Projeto |
| Trilho: medidor | Role para conhecer o escritório (00 a 100) | Projeto |
| História em uma frase | Bárbara e Higor construíram a parceria desde o ensino médio e a levaram para a advocacia. Em 2015, escolheram Sousa como sede do escritório. · Resumo da história contada no site oficial do escritório. | SO (seção "nossa história") |
| História: foto | Equipe do escritório na sala de reuniões | SO (`EquipeDesktop.png`) |
| Número 1 | **11** anos de atuação em Sousa, contados desde 2015 | Calculado (ano atual − 2015). O SO também diz 11 anos. |
| Número 2 | **32+** áreas do Direito, segundo informa o escritório | SO ("mais de 32 áreas") |
| Número 3 | **2** sócios-fundadores | SO e CNPJ |
| Índice de áreas | Título **Em que o escritório pode ajudar** · As oito áreas que o escritório destaca em seu site. Ele informa atuar em mais de 32. · as oito áreas com a definição de cada uma (tabela da página 2) | SO (oito áreas e "mais de 32"); definições do projeto |
| Índice: convite e CTA | Não encontrou a sua área? Conte o seu caso ao escritório e ele orienta o melhor caminho. · **Falar com o escritório** (vai a Contato) | Projeto |
| Onde estamos | Título **Endereço e horário** (era "No centro de Sousa", que repetia a manchete 2 do trilho) · Rua Lafaiete Píres Ferreira, nº 35, Centro — Sousa/PB, CEP 58800-510. · Atendimento por telefone e presencial: segunda a sexta-feira, das 07h30 às 12h00 e das 13h30 às 18h00. | SO; GM |
| Onde estamos: CTAs | **Ver no mapa** (Google Maps) · **Todos os contatos** (vai a Contato) | Projeto |
| Onde estamos: foto | Fachada do escritório, com o letreiro dourado sobre mármore escuro | SO (`estrutura.png`, recortada) |
| Chamada final | **Fale com a MFV.** (era "Fale com o escritório.", que repetia a manchete 3 do trilho) · Conte o seu caso. A conversa pode começar agora, pelo WhatsApp. · CTAs **Falar pelo WhatsApp** e **Solicitar consulta** (vai ao formulário de Contato) | Projeto |
| Chamada final: foto de fundo (ilustrativa) | A ponta da mesa da sala de reuniões pronta para a consulta: pasta de couro, caneta, copo d'água e a cadeira virada para quem chega. Sem pessoas e sem texto. | Gerada com IA a partir da sala de reuniões real (prompt H em [docs/midia-ia/prompts.md](docs/midia-ia/prompts.md)) |

## 2. Áreas de atuação (`/areas-de-atuacao`)

| Seção | Texto no site | Fonte |
|---|---|---|
| Rótulo e título | Áreas de atuação · **Direito para empresas e para pessoas** | Projeto |
| Topo: foto (ilustrativa) | Pastas e papéis amarrados com fita sobre uma mesa de mármore escuro, ao lado de uma luminária de latão. Sem texto legível. | Gerada com IA (prompt D) |
| Introdução | O escritório informa atuar em mais de 32 áreas do Direito. Estas são as oito que ele destaca em seu site. | SO |
| Convite final | **Não encontrou a sua área?** · A lista completa tem mais de 32 áreas. Conte o seu caso ao escritório e ele orienta o melhor caminho. | SO; projeto |
| CTA | **Entrar em contato** (vai a Contato) | Projeto |

Os **nomes** das oito áreas são os que o SO destaca. As **definições** foram escritas para este projeto como explicações neutras do que cada área abrange. Elas não descrevem resultados nem diferenciais do escritório.

| Área | Definição usada |
|---|---|
| Empresarial | Assessoria jurídica a empresas em diferentes estágios do negócio. (SO) |
| Trabalhista | Relações entre empregadores e trabalhadores: orientação, prevenção e defesa de direitos. |
| Consumidor | Conflitos nas relações de consumo, envolvendo produtos e serviços. |
| Saúde | Questões jurídicas que envolvem planos de saúde, tratamentos e serviços de saúde. |
| Administrativo | Relações com a administração pública: processos, contratos e servidores. |
| Civil | Contratos, responsabilidade civil, propriedade e demais relações entre pessoas. |
| Família e Sucessões | Questões de família, como divórcio e guarda, e de sucessões, como inventário e herança. |
| Previdenciário | Benefícios e direitos junto à Previdência Social. |

> Confirme com o escritório se quer manter essas definições. O SO afirma haver mais de 32 áreas, mas não publica a lista completa.

## 3. O escritório (`/escritorio`)

| Seção | Texto no site | Fonte |
|---|---|---|
| Rótulo e título | O escritório · **Um escritório de Sousa, desde 2015** | SO |
| Topo: foto (ilustrativa) | O lustre de anéis dourados da sala de reuniões, contra a parede de madeira | Gerada com IA a partir da sala de reuniões real (prompt I em [docs/midia-ia/prompts.md](docs/midia-ia/prompts.md)). Até 30/11 era o quadro final do vídeo; o guia da A2 pede imagem própria por página |
| Subtítulo | Há 11 anos, a MFV Advocacia atende empresas e pessoas físicas na Paraíba. | SO; cálculo |
| História | Título **A história do escritório** · O escritório foi fundado por Bárbara de Melo Fernandes e Higor Vasconcelos de Almeida, sócios desde a origem. A parceria dos dois vem do ensino médio e se consolidou na advocacia. · A sede fica em Sousa desde 2015. A principal frente é a assessoria a empresas, em diferentes estágios do negócio. Pessoas físicas também são atendidas, tanto na orientação quanto nas ações judiciais. | SO |
| História: foto | Retrato de duas pessoas da equipe diante de uma parede de mármore iluminada. Legenda: Foto da seção de história do site oficial do escritório. | SO (`DSC_9192.jpg`) |
| Equipe | Rótulo Sócios-fundadores · título **Equipe** · Dra. Bárbara de Melo Fernandes Vasconcelos, OAB/PB 19.571, sócia-fundadora · Dr. Higor Vasconcelos de Almeida, OAB/PB 19.503, sócio-fundador | CNPJ (administradores) e OAB (inscrições) |
| Eventos e conteúdo | Título **Eventos e conteúdo** · O escritório publica conteúdo e promove encontros. Os links abrem o site oficial. · **Palestras e workshops**: O escritório promove encontros voltados ao público empresarial. · **Blog**: Notícias publicadas pelo escritório no site oficial. · **MFV Cast**: Podcast do escritório. | SO |
| Eventos: CTA | **Abrir no site oficial** (um link para cada item, abre em outra aba) | SO |
| Fecho | **Fale com a MFV.** · O site oficial indica como parceiro o escritório MZA — Mouzalas Azevedo. | SO |
| Fecho: CTAs | **Falar com a MFV** (vai a Contato) · **Conhecer a MZA** (site da MZA, outra aba) | Projeto; SO |

## 4. Contato (`/contato`)

| Seção | Texto no site | Fonte |
|---|---|---|
| Rótulo e título | Contato · **Fale com o escritório** | Projeto |
| Topo: foto (ilustrativa) | A sala de reuniões do escritório, vazia | Editada com IA a partir da foto da equipe do SO (`EquipeDesktop.png`): as pessoas foram tiradas, e o nome na TV veio da foto original |
| Introdução | Escolha o canal que preferir. O atendimento por telefone e presencial é de segunda a sexta-feira. | SO |

| Canal | Dado | CTA | Fonte |
|---|---|---|---|
| WhatsApp e telefone | +55 (83) 98122-9292 | Número abre o WhatsApp; **Ligar** chama o telefone | SO |
| E-mail | contato@mfv.adv.br (As respostas chegam em horário comercial.) | Abre o programa de e-mail | SO |
| Endereço | Rua Lafaiete Píres Ferreira, nº 35, Centro — Sousa/PB, CEP 58800-510 | **Ver no mapa** | SO; GM |
| Horário | Segunda a sexta-feira, das 07h30 às 12h00 e das 13h30 às 18h00 | | SO |
| Redes sociais | Instagram @mfvadvogados · Facebook (facebook.com/melofernandesevasconcelos) | Abrem em outra aba | SO |

| Formulário | Texto no site |
|---|---|
| Título | **Solicitar consulta** |
| Explicação | Conte o essencial do seu caso e abra a conversa no WhatsApp com o pedido pronto. O que você digita não fica guardado neste site. |
| Campos | Seu nome · Área do seu caso (Ainda não sei: explico no resumo, ou uma das oito áreas) · Melhor dia e horário · Resumo do caso |
| CTA | **Abrir conversa no WhatsApp** |

O formulário não envia dados a este site: ele monta o texto e abre o WhatsApp com a conversa pronta.

## 5. Artigos (`/artigos`)

| Seção | Texto no site | Fonte |
|---|---|---|
| Rótulo e título | Artigos · **Artigos do escritório** | Projeto |
| Topo: foto (ilustrativa) | Um livro aberto de páginas lisas sobre uma mesa de madeira escura, com livros de capa escura ao fundo | Gerada com IA (prompt E) |
| Introdução | Textos publicados no blog do escritório. Cada título abre o artigo no site oficial, em outra aba. | SO (blog) |

| Artigo (título como publicado) | Data | Link | Fonte |
|---|---|---|---|
| **Compliance empresarial: por onde começar** | 1 de março de 2026 | Ler no site oficial | SO (`/blog/compliance-empresarial-por-onde-comecar`) |
| **Agenda de eventos 2026: atualização e mercado** | 10 de fevereiro de 2026 | Ler no site oficial | SO (`/blog/agenda-eventos-2026`) |
| **Contratos essenciais para empresas: o básico bem feito** | 20 de janeiro de 2026 | Ler no site oficial | SO (`/blog/contratos-essenciais-para-empresas`) |
| **MFV celebra 10 anos de atuacao** | 1 de agosto de 2025 | Ler no site oficial | SO (`/blog/mfv-10-anos`) |

Os títulos são copiados como o blog os publica, inclusive sem acento em "atuacao". Não há resumos: o texto de alguns artigos traz promessas de resultado, e o site não repete isso (Provimento 205/2021).

| Chamada final | Texto no site | CTA | Fonte |
|---|---|---|---|
| **Quer conversar sobre o seu caso?** | Quer conversar sobre o seu caso? | **Solicitar consulta** (vai ao formulário de Contato) | Projeto |

## Páginas de apoio

- **Termos de uso** (`/termos`) e **Privacidade** (`/privacidade`) são textos escritos para este projeto. Dizem que o site é um redesign acadêmico, que não é o site oficial, que a marca e as mídias pertencem ao escritório e como o site trata dados. Não têm fonte externa.
- **Erro 404:** título "Página não encontrada" · "O endereço pode ter mudado ou ter sido digitado errado." · CTAs **Voltar ao início** e **Falar com o escritório**.
- **Área restrita** (`/login`): texto de acesso da equipe. Não faz parte do site público.

## Revisão do texto (roteiro, etapa 4)

- Sem Lorem Ipsum, sem depoimentos, sem resultados de causas, sem preços e sem comparações.
- Frases genéricas como "soluções", "excelência" e "tradição" não aparecem nas páginas públicas (busca feita nos templates públicos e em `servicos/conteudo_publico.py`).
- As definições das oito áreas são o único texto escrito do zero para o site. Estão marcadas acima como definições do projeto e aguardam confirmação do escritório.

## Revisão da Avaliação 2 (01/12/2026)

Etapa 1 do guia da A2: o texto de todas as páginas foi revisto, com atenção especial à Home. Para cada título, subtítulo e CTA a pergunta foi: o que o visitante deve **perceber, sentir ou fazer** ao ler? A regra não muda: benefício de processo, nunca de resultado (veja "Limites da persuasão" no [briefing.md](briefing.md)). As tabelas acima já trazem o texto novo.

### Início: o que mudou

A Home da A1 descrevia características ("Advocacia em Sousa, Paraíba", "Para empresas e para pessoas", "No centro de Sousa"). Na A2 cada texto passa a dizer o que o visitante ganha, e cada manchete fala com um dos dois públicos do briefing.

| Lugar | A1 | A2 | Finalidade |
|---|---|---|---|
| Hero: subtítulo | Advocacia em Sousa, Paraíba, desde 2015. | Advocacia próxima para empresas e pessoas de Sousa e região, desde 2015. | A proposta de valor numa linha: proximidade, para quem é, onde e há quanto tempo. O visitante *percebe* que o site é para ele. |
| Manchete 1 | Atuação · Para empresas e para pessoas. | Empresas · Para cada fase do seu negócio. | Fala com o empresário: *sentir* que terá acompanhamento, não um atendimento avulso. |
| Manchete 2 | Onde estamos · No centro de Sousa. | Pessoas · Um caminho para o seu caso. | Fala com a pessoa física: *perceber* que o problema dela tem nome e lugar aqui. |
| Manchete 3 | Contato · Fale com o escritório. | Atendimento · Perto de você, em Sousa. | Proximidade como benefício, com o endereço e o horário como prova. |
| Chamada final | Fale com a MFV. (só os botões) | Fale com a MFV. · Conte o seu caso. A conversa pode começar agora, pelo WhatsApp. | Baixa a barreira do primeiro contato. A foto nova da sala pronta para receber reforça o convite. |

Ficaram iguais, porque já cumpriam a finalidade:
- o título da hero (o nome do escritório) e os botões "Falar pelo WhatsApp" e "Conhecer o escritório";
- a história em uma frase;
- os números;
- o índice de áreas, com o convite "Não encontrou a sua área?";
- o endereço e o horário.

As manchetes têm no máximo duas linhas de cerca de 15 letras, porque o título tem `max-width: 12ch`. A versão "Um caminho claro" quebrava em três linhas e foi encurtada (ciclo 11 do [auditoria.md](auditoria.md)).

### Demais páginas: revistas e mantidas

| Página | Texto-chave | Finalidade |
|---|---|---|
| Áreas de atuação | **Direito para empresas e para pessoas** e as oito definições | As definições traduzem o nome técnico em situações reais ("conflitos nas relações de consumo"), que é a passagem de característica a benefício que o guia pede |
| O escritório | **Um escritório de Sousa, desde 2015** e a história dos sócios | Raiz local, tempo de casa e pessoas reais com nome e OAB. O topo ganhou imagem própria (o lustre da sala de reuniões) |
| Artigos | **Artigos do escritório** · **Quer conversar sobre o seu caso?** | Autoridade pelo conteúdo, e o próximo passo para quem leu |
| Contato | **Solicitar consulta** · "O que você digita não fica guardado neste site." · **Abrir conversa no WhatsApp** | Dois benefícios reais (a mensagem sai pronta e nada fica guardado), e um CTA que diz exatamente o que acontece |

Busca feita em 01/12/2026 nos templates públicos e em `servicos/conteudo_publico.py`: "soluções", "excelência", "tradição", "garantia", "líder" e "resultado garantido" não aparecem. "O melhor" aparece só em "ele orienta o melhor caminho", que fala da orientação ao caso e não compara o escritório com outros.

## Verificado, mas **não publicado** (e por quê)

| Informação | Por que ficou de fora |
|---|---|
| **Avaliações do Google:** nota 5,0 com 31 avaliações (GM, 06/11/2026), e três comentários de clientes | O Provimento 205/2021 da OAB restringe depoimentos de clientes na publicidade da advocacia, conforme resumos de materiais da OAB/SC e artigos jurídicos. Os autores também não autorizaram a reprodução. Se o escritório concordar, dá para exibir só a nota com link para o Google. Confirme na OAB/PB antes. |
| Cargo de vice-presidente da OAB Subseção Sousa (Bárbara) e integração ao TED da OAB/PB (Higor) | Aparecem em notícias, mas não no SO. O código antigo trazia esses cargos sem fonte, e eles foram removidos dos dados. |
| Telefone secundário (83) 98804-0135 | Consta só em cadastro de CNPJ, no formato com 9 dígitos. O código antigo trazia uma versão com 8 dígitos, que estava errada. Não aparece no SO. |
| E-mails pessoais dos sócios | Não são publicados pelo SO. |
| Fotos individuais com nome | O escritório não diz quem é quem nas fotos. Por isso nenhuma foto está ligada a um nome. |
| Varas, tribunais e "bases legais" por área | Estavam no código antigo sem fonte do escritório. Foram removidas do site público. |
| Vídeos `MFV1.mp4` e `MFV3.mp4` do SO | Não usados: são mídia do escritório e pesam 15 MB e 2 MB. Desde 30/11/2026 o trilho da Home usa um vídeo próprio de 8 s (3,4 MB, sem som), gerado com IA a partir da foto da fachada. |

## Divergências entre fontes

| Dado | O que as fontes dizem | Decisão |
|---|---|---|
| Horário | SO: 07h30–12h00 e 13h30–18h00 · código antigo: 08h00–12h00 e 14h00–18h00 | SO (o GM também abre às 07h30) |
| Instagram | SO: @mfvadvogados · código antigo: @mfvadvocacia | SO |
| Data de abertura | CNPJ: 18/03/2015 · código antigo: 30/03/2015 · SO: 2015 | Só o ano, 2015 |
| Telefone | SO: 98122-9292 · GM: (83) 98199-9292 | SO. **Confirme com o escritório**, o GM pode estar desatualizado. |
| Grafia da rua | SO e GM: Lafaiete Píres Ferreira · CNPJ: Lafayette Pires Ferreira | SO |

## Mídia e direitos

Logotipo, fotos e vídeos são do escritório e foram copiados de mfv.adv.br para este projeto acadêmico. Eles estão otimizados em `static/img/`. O rodapé e os termos dizem isso. **Antes de publicar este site fora da sala de aula, peça autorização ao escritório.**

### Mídia gerada com IA (30/11/2026)

O vídeo da Home, as fotos do topo de Áreas de atuação, O escritório, Artigos e Contato e a foto da chamada final da Home foram feitos no Google Flow (Nano Banana Pro para imagem e Veo 3.1 para vídeo). Os prompts seguem os 7 princípios da aula e estão todos em [docs/midia-ia/prompts.md](docs/midia-ia/prompts.md), com a finalidade de cada imagem.

| Mídia | Parte de | O que vem da foto e o que a IA fez |
|---|---|---|
| Vídeo da Home (`static/video/`) e o pôster | Foto da fachada (`estrutura.png`) | Letreiro, mármore e monograma vêm da foto. A IA gerou o quadro inicial e o final a partir dela e fez a aproximação entre os dois. |
| Topo de O escritório (01/12/2026) | Sala de reuniões sem as pessoas (a mesma do topo de Contato) | O lustre de três anéis é o da foto; a IA fez o close e o enquadramento. |
| Chamada final da Home (01/12/2026) | Sala de reuniões sem as pessoas | Mesa, cadeiras, parede e lustre são os da sala; pasta, caneta e copo foram postos pela IA. |
| Topo de Contato | Foto da equipe (`EquipeDesktop.png`) | A sala é a da foto. A IA tirou as quatro pessoas e completou o que estava atrás delas. O nome na TV foi recolocado da foto original. |
| Topos de Áreas de atuação e de Artigos | Nenhuma foto | Natureza-morta ilustrativa (pastas, livros), sem texto legível. |
| Prévia do link compartilhado (`static/img/compartilhar-mfv.jpg`, Open Graph) | Pôster do vídeo da Home | Recorte 1200×630 do primeiro quadro do vídeo. As letras do letreiro foram conferidas com zoom (ciclo 9). |

Regras seguidas: nenhuma pessoa gerada, nenhum texto inventado e nada de balança, martelo ou estátua (Provimento 205/2021). Cada imagem foi conferida com zoom antes de entrar no site. As letras que a IA escreveu errado foram corrigidas com letras da foto real ou da própria imagem, como explica o arquivo de prompts. As fotos dos topos são decorativas (`alt=""`). O pedido de autorização acima vale também para elas, porque partem das fotos do escritório.
