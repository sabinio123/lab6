LABORATORIUM 5 – KONTENERYZACJA PIPELINE'U ML
Projekt przygotowany na bazie przesłanego Lab 3 (zbiór Wine i moduły data_prep.py, train.py, evaluate.py).

1. Wypakuj folder Lab05_IUM_Sebastian_Smaruj i otwórz PowerShell w tym folderze.
2. Sprawdź pliki:
   dir
   dir data
3. Zbuduj obraz:
   docker compose build
4. Uruchom obie usługi:
   docker compose up -d
5. Sprawdź kontenery i logi:
   docker compose ps -a
   docker compose logs train
   docker compose logs visualize
6. Sprawdź, czy model i wyniki są na hoście:
   dir .\models
   dir .\wyniki
   Get-Content .\wyniki\wyniki.txt
7. Otwórz w przeglądarce:
   http://localhost:8080
8. Sprawdź limity i zużycie zasobów:
   docker inspect lab05-train --format '{{.HostConfig.Memory}}'
   docker inspect lab05-train --format '{{.HostConfig.NanoCpus}}'
   docker stats
9. Porównanie obrazu przed i po .dockerignore:
   docker images
   docker build --no-cache -t lab05-ml:bez-dockerignore -f Dockerfile .
   docker images
   (Aby wykonać rzetelne porównanie, na potrzeby testu tymczasowo usuń/zmień nazwę .dockerignore, zbuduj obraz, a następnie przywróć plik. Nie usuwaj data/ ani models/ z projektu.)
10. Zakończenie:
   docker compose down

UWAGA:
- Usługa train wykonuje train.py oraz evaluate.py, zapisuje model w ./models i wyniki w ./wyniki.
- Po zakończeniu pipeline'u train pozostaje uruchomiony jako prosty endpoint statusu na porcie 5000.
- Usługa visualize łączy się z adresem http://train:5000/status po nazwie usługi w sieci Compose, a następnie udostępnia katalog ./wyniki na porcie 8080.
- depends_on ustala kolejność uruchamiania; skrypt visualize dodatkowo ponawia próbę połączenia, aż train będzie gotowy.
- Limity train: 2 GB RAM i 1.5 CPU.
