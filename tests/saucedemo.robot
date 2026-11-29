*** Settings ***
Documentation     Fluxos de login, carrinho e logout no Sauce Demo.
Library           ../libraries/SauceDemo.py
Test Setup        Abrir Sauce Demo    ${BASE_URL}    ${HEADLESS}
Test Teardown     Fechar navegador

*** Variables ***
${BASE_URL}         https://www.saucedemo.com/
${HEADLESS}         True
${USUARIO_VALIDO}   standard_user
${SENHA_VALIDA}     secret_sauce
${PRODUTO}          Sauce Labs Backpack
${ERRO_LOGIN}       Epic sadface: Username and password do not match any user in this service

*** Test Cases ***
Login com sucesso
    Fazer login    ${USUARIO_VALIDO}    ${SENHA_VALIDA}
    Validar página de produtos    ${BASE_URL}

Login inválido
    Fazer login    usuario_invalido    senha_invalida
    Validar erro de login    ${ERRO_LOGIN}

Adição de produto ao carrinho
    Fazer login    ${USUARIO_VALIDO}    ${SENHA_VALIDA}
    Adicionar produto ao carrinho    ${PRODUTO}
    Abrir carrinho
    Validar produto no carrinho    ${PRODUTO}

Logout
    Fazer login    ${USUARIO_VALIDO}    ${SENHA_VALIDA}
    Fazer logout
    Validar tela de login    ${BASE_URL}
