from selenium import webdriver
from selenium.webdriver.common.by import By
import time

print("👻 Acordando o fantasma...")

# 1. Abre o Google Chrome
navegador = webdriver.Chrome()

# 2. Acessa o site do Google
print("🌐 Abrindo o Google...")
navegador.get("https://www.google.com")
time.sleep(2) # Pausa de 2 segundos para você ver a tela abrindo

# 3. Encontra a barra de pesquisa do Google (o nome interno dela é 'q')
barra_de_pesquisa = navegador.find_element(By.NAME, "q")

# 4. Digita o texto que queremos buscar
print("⌨️ Digitando na barra de pesquisa...")
barra_de_pesquisa.send_keys("Visie Padrões Web")
time.sleep(2) # Pausa para você ver o texto digitado

# 5. Aperta o "Enter" para pesquisar
print("🔍 Pesquisando...")
barra_de_pesquisa.submit()
time.sleep(4) # Pausa de 4 segundos para você ver os resultados

# 6. Fecha o navegador e encerra o robô
print("👋 Trabalho concluído. Fechando o navegador!")
navegador.quit()