# Deník

## TODO
- [x] Otestovat spuštění main.py v DBDefinitions - funguje
- [ ] Testovací data
- [ ] Zjistit roli uživatele
- [x] Otestovat spuštění main.py v ServiceDefinitions - funguje
- [x] Otestovat endpointy - funguje

## 15. 12. 2026

### Změny
- Přidání endpointů voyager, doc, ui a tests
- Oprava problému s lastchange v CallsGQLModel (test na endpointu tests prochází)

### K vyřešení
- Otestovat endpointy

## 14. 12. 2026

### Změny
- Oprava mutace update

## 21. 11. 2026

### Změny
- Při částečné úpravě se neměněné (nezmíněné) hodnoty nezmění na None, ale zůstanou zachovány
- Oprava problému s time zone způsobena při převodu z ISO formátu na datetime objekt
- Přidán json soubor pro vytváření záznamů do databáze

### K vyřešení
- Mutace update nevrací chybovou hlášku, ale null / none hodnoty

## 12. 11. 2026

### Změny
- Services - registrace services, metody

### K vyřešení
- Opravit chování při částečné aktualizaci, kdy dochází k přepisování nezměněných hodnot na `None`
- Problém s time zone při převodu formátů

## 26. 10. 2026

### Změny
- Přidání terminálových skriptů (Linux a Win) pro generování náhodných UUID

## 25. 10. 2026

### Změny
- Fungující naplnění databáze pomocí systemdata.json a seed.py

## 16. 10. 2026

### Změny
- Úprava atributů v ProgramModel.py a CallModel.py, aby fungovalo spuštění main.py

## 15. 10. 2026

### Změny
- Kód v souborech pro modely
- Loadery v Dataloaders
- Service
- GQLModel

### K vyřešení
- Otestovat
- Podívat se na práva uživatele pro programs (zatím tam je plánovací administrátor z ukázkového Eventu)

## 12. 10. 2026

### Změny
- Vytvoření kostry pro modely