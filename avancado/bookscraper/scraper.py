from selenium.webdriver.common.by import By
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
import csv
from os import system
import sys


# PEGA OS DADOS DOS LIVROS ###########################################################################
def scraper(books, data_list, driver_):
    driver_.get(books)  # abrindo o link do livro

    name = driver_.find_element(By.CSS_SELECTOR, ".col-sm-6 h1").text  # extrai o nome do livro
    stock = driver_.find_element(By.CSS_SELECTOR, ".instock").text  # extrai o estoque do livro
    price = driver_.find_element(By.CSS_SELECTOR, ".price_color").text  # extrai o preço do livro

    data_list.append([name, stock, price])  # adicionando a lista de dados
######################################################################################################


# FUNÇÃO QUE SALVA OS DADOS DOS LIVROS NO CSV ########################################################
def save_info_books(path_info_books, data_list):
    with open(path_info_books, "w", newline="", encoding="utf8") as f:  # abrindo o dataframe dos livros
        writer = csv.writer(f)  # cria "quem" vai escrever no arquivo csv

        if f.tell() == 0:  # se a quatida de caracteres for 0, escreve "nome", "preço" e "estoque"
            writer.writerow(["nome", "estoque", "preço"])  # escreve o cabeçalho
        writer.writerows(data_list)  # escreve a lista com os dados no arquivo csv
######################################################################################################


def main():
    # ABRINDO O CHROME ########################################################
    driver = webdriver.Chrome()  # abre o navegador
    wait = WebDriverWait(driver, 10)  # tempo de espera de abertura do chrome

    data = []
    INFO_BOOKS_PATH = "info_books.csv"  # caminho do arquivo csv
    ###################################################################################

    try:
        # Buscando os elementos ###########################################################
        books_pages = [
            f"http://books.toscrape.com/catalogue/page-{n}.html"for n in range(1, 10)
        ]  # armazena cada página em uma lista
        
        books_links = []  # link dos livros

        for page in books_pages:
            driver.get(page)  # abrindo cada página da lista de páginas
            books = driver.find_elements(By.CSS_SELECTOR, ".image_container a")  # pegando 
            # cada link dentro da classe HTML image_container
            books_urls = [link.get_attribute("href") for link in books]  # criando a lista de
            # links de cada livro
            
            books_links.extend(books_urls)
            books_urls = []

        print(books_links, end="\n\n")
        
        for book in books_links:
            scraper(book, data, driver)

        system("cls")
        print(data)

        save_info_books(INFO_BOOKS_PATH, data)  # salvando os dados no .csv# Abrindo o navegador #############################################################
    finally:
        # se a variável driver, estiver no escopo local da função, e seja um valor real/verdadeiro, sai do driver
        if "driver" in locals() and driver:
            driver.quit()


if __name__ == "__main__":
    main()
