# 🛡️ Insurance Predictor — Classificação de Perfis com Machine Learning (2026)

<p align="center">
  <img src="https://capsule-render.vercel.app/api?type=rect&color=gradient&customColorList=12,14,20&height=120&text=Insurance+Predictor&fontAlign=50&fontSize=42&desc=Inteligência+Artificial+aplicada+ao+Setor+de+Seguros&descAlign=50&descAlignY=75" alt="Banner Projeto" />
</p>

<p align="center">  
  <a href="https://git.io/typing-svg">  
    <img src="https://readme-typing-svg.herokuapp.com?font=Fira+Code&weight=700&size=22&duration=4000&pause=1000&color=58A6FF&center=true&vCenter=true&width=700&lines=Machine+Learning+na+Vida+Real;Predição+de+Perfil+de+Seguro;Random+Forest+Classifier;Data+Cleaning+%26+Encoding;Python+%26+Streamlit;Ciência+de+Dados;Portfólio+Técnico+•+BairesDev+Context" alt="Typing SVG"/>  
  </a>  
</p>

<p align="center">  
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">  
  <img alt="Streamlit" src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white">  
  <img alt="Scikit-Learn" src="https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikit-learn&logoColor=white">  
  <img alt="Pandas" src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white">  
  <img alt="Git" src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white">  
</p>

---

## 📌 Sobre o Projeto

Este repositório contém uma solução de **Machine Learning** focada na automação de análise de risco para o setor de seguros. O projeto resolve o desafio de prever a categoria de "Target" de um cliente com base em variáveis demográficas e de consumo de produtos.

A solução foi desenvolvida utilizando um fluxo completo de Ciência de Dados, desde o tratamento de dados brutos até a criação de uma interface interativa para usuários finais.

---

## ❓ O Problema de Negócio

> Como uma seguradora pode utilizar dados históricos de distribuidores, produtos e destinos para prever com precisão o perfil de novos clientes, otimizando o tempo de resposta e a precisão da oferta?

---

## ⚙️ Arquitetura Técnica

| Etapa           | Ferramenta/Técnica | Objetivo                                                                      |
| :-------------- | :----------------- | :---------------------------------------------------------------------------- |
| **Limpeza**     | `Pandas (ffill)`   | Garantir a integridade dos dados preenchendo valores ausentes.                |
| **Codificação** | `LabelEncoder`     | Converter categorias de texto (Gênero, Destino, etc) em números processáveis. |
| **Modelo**      | `Random Forest`    | Algoritmo robusto de árvores de decisão para classificação.                   |
| **Interface**   | `Streamlit`        | Proporcionar uma experiência visual e interativa para a predição.             |

---

## 🗂️ Estrutura do Repositório

```
ml-insurance-predictor/
│
├── data/                    # Datasets (Train e Test)
├── notebooks/               # Análise exploratória inicial
├── app.py                   # Interface visual (Streamlit)
├── model_trainer.py         # Script de treinamento do modelo
├── requirements.txt         # Dependências do projeto
└── README.md                # Guia principal
```
---

## 🔄 Fluxo do Sistema

```mermaid  
flowchart TD  
    A([👤 Usuário insere dados]) --> B[🛠️ Pré-processamento]  
    B --> C[🔡 Label Encoding]  
    C --> D[🧠 Random Forest]  
    D --> E{Análise de Probabilidade}  
    E -->|Risco >= 10%| F([⚠️ Perfil de Risco])
    E -->|Risco < 10%| G([✅ Perfil Normal])

    style A fill:#4A90D9,stroke:#fff,color:#fff  
    style D fill:#1A5FA8,stroke:#fff,color:#fff  
    style F fill:#ffc107,stroke:#333,color:#333
    style G fill:#28a745,stroke:#fff,color:#fff
```

## 📊 Metodologia de Análise
A performance do modelo é avaliada através da métrica F1-Score (Weighted), escolhida por ser ideal para lidar com possíveis desbalanceamentos entre as classes de seguros, garantindo que o modelo seja justo tanto para perfis comuns quanto raros.

## 🧠 Desafio Técnico: Classes Desbalanceadas e Regra de Negócio
Durante a análise exploratória, identificou-se um forte desbalanceamento na base de dados original: ~95% dos registros eram 'Perfil Normal (0)' e apenas ~5% 'Perfil de Risco (1)'.

Mesmo utilizando técnicas de balanceamento (class_weight='balanced'), modelos baseados em árvores tendem a classificar casos de risco como normais caso não atinjam o threshold (ponto de corte) padrão matemático de 50%.

    💡 A Solução Implementada: > Em vez de forçar o modelo a gerar falsos positivos, a arquitetura foi adaptada para utilizar probabilidades precisas (predict_proba) aliadas a uma Regra de Negócios. Sabendo que a média de risco da seguradora é de 4.6%, a interface foi programada para sinalizar um Perfil de Risco sempre que a probabilidade calculada ultrapassar 10% (mais que o dobro do risco normal). Isso resultou em uma ferramenta altamente segura, realista e aplicável ao mercado corporativo.

## 🚀 Como Executar Localmente

   ```bash
   # 1. Clone o repositório  
   git clone [https://github.com/skyzinha-chan/ml-insurance-classifier.git](https://github.com/skyzinha-chan/ml-insurance-predictor.git)  
   
   cd ml-insurance-predictor 

   # 2. Instale as dependências  
   pip install -r requirements.txt 
   
   # 3. Rode a aplicação visual  
   streamlit run app.py

```
## 🚀 Como acessar o Streamlit

A aplicação está hospedada na nuvem e pode ser acessada diretamente pelo navegador ou celular, sem instalação:

## [🔗 Insurance Predictor — Classificação de Perfis com Machine Learning](https://ml-insurance-classifier.streamlit.app/)



---


## 🧑‍💻 Autora

<div align="center">

| Nome                        |                                                      GitHub                                                      |                                                                  LinkedIn                                                                  |                                                             Instagram                                                             |
| :-------------------------- | :--------------------------------------------------------------------------------------------------------------: | :----------------------------------------------------------------------------------------------------------------------------------------: | :-------------------------------------------------------------------------------------------------------------------------------: |
| **Talita Mendonça Marques** | [![GitHub](https://img.shields.io/badge/GitHub-181717?style=flat&logo=github)](https://github.com/skyzinha-chan) | [![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat&logo=linkedin)](https://www.linkedin.com/in/talita-mendonca-marques/) | [![Instagram](https://img.shields.io/badge/Instagram-E4405F?style=flat&logo=instagram)](https://www.instagram.com/skyzinha_chan/) |

<br>

<a href="https://github.com/skyzinha-chan">  
  <img src="https://github.com/skyzinha-chan.png"   
       width="150"   
       alt="Foto de Talita Mendonça Marques"   
       style="border-radius: 50%;"/>  
</a>

<p>  
  Licenciatura em Computação<br>  
  Instituto Federal de Mato Grosso do Sul —  
  <b>Campus Jardim</b><br>  
  Trabalho de Conclusão de Curso — 2026  
</p>

</div>

---

## ⚖️ Licença

 
Este projeto está licenciado sob a
[Licença MIT](LICENSE).  


---

<div align="center">

⭐ Se este projeto foi útil para você,  
considere deixar uma estrela no repositório!

_Desenvolvido com ❤️ por  
[Talita Mendonça Marques](https://github.com/skyzinha-chan) como parte de estudos avançados em Inteligência Artificial e Ciência de Dados._ 

</div> 