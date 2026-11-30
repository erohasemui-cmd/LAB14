# Практикалық жұмыс №14: CI/CD және Continuous Testing
Тақырыбы: HealthCore Service Continuous Testing Pipeline

## Репозиторийді GitHub-қа жүктеу (1-2 қадамдар):
1. Осы қалта ішінде Git репозиторийін ашыңыз:
   ```bash
   git init
   git branch -M main
   git add .
   git commit -m "feat: initial commit with CI/CD pipeline and tests"
   ```
2. GitHub-та жаңа бос репозиторий ашып, байланыстырыңыз:
   ```bash
   git remote add origin https://github.com/<YOUR_USERNAME>/<REPO_NAME>.git
   git push -u origin main
   ```
3. GitHub-та **Actions** бөліміне өтіп, pipeline автоматты түрде іске қосылғанын көріңіз.

## Әдейі қате жасап көру (13–15 қадамдар):
1. `test_service.py` файлында `assert service.calculate_dosage(70.0, 25) == 700.0` орнына `999.0` жазыңыз.
2. `git commit -am "test: introduce bug" && git push` орындаңыз.
3. GitHub Actions-та қызыл түспен **Failed Pipeline** шығады.
4. Қатені түзетіп қайта push жасаңыз -> жасыл **Passed Pipeline**.
