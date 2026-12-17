*** Settings ***
Library    ../AppLibrary.py

Test Setup        Open Application
Test Teardown     Close Application


*** Test Cases ***
Front Page Offers All Game Modes
    Page Should Contain    Kivi-paperi-sakset
    Page Should Contain    Ihmistä vastaan
    Page Should Contain    Tekoälyä vastaan
    Page Should Contain    Parannettua tekoälyä vastaan

Human Game Records A Win
    Reset Game
    Start Game    human
    Page Should Contain    Ihmistä vastaan
    Play Human Round    rock    scissors
    Score Should Be    1    0    0
    Page Should Contain    Kivi vastaan Sakset

AI Game Records A Loss
    Reset Game
    Start Game    ai
    Page Should Contain    Tekoälyä vastaan
    Play AI Round    rock
    Score Should Be    0    0    1
    Page Should Contain    Kivi vastaan Paperi

Improved AI Game Starts And Accepts A Move
    Reset Game
    Start Game    improved ai
    Page Should Contain    Parannettua tekoälyä vastaan
    Play AI Round    rock
    Page Should Contain    Kivi vastaan Kivi

Invalid Move Shows An Error
    Reset Game
    Start Game    ai
    Play Invalid Move
    Page Should Contain    Valitse kivi, paperi tai sakset.
    Score Should Be    0    0    0

Reset Returns To Mode Selection
    Start Game    human
    Reset Game
    Page Should Contain    Valitse pelimuoto.

Human Game Ends At Three Wins With Two Point Lead
    Reset Game
    Start Game    human
    Play Human Round    rock    scissors
    Play Human Round    rock    scissors
    Play Human Round    rock    scissors
    Score Should Be    3    0    0
    Page Should Contain    Peli päättyi
    Page Should Contain    Pelaaja 1 voitti

Second Player Wins At Three Wins With Two Point Lead
    Reset Game
    Start Game    human
    Play Human Round    rock    paper
    Play Human Round    rock    paper
    Play Human Round    rock    paper
    Score Should Be    0    0    3
    Page Should Contain    Peli päättyi
    Page Should Contain    Pelaaja 2 voitti
