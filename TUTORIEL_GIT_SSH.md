# Tutoriel Complet : Git + SSH pour Windows

## 📦 ÉTAPE 1 : Installer Git

**Windows :**
1. Allez sur https://git-scm.com/download/win
2. Téléchargez et installez Git
3. Options recommandées pendant l'installation :
   - Use Git from the Windows Command Prompt
   - Checkout Windows-style, commit Unix-style line endings
   - Use Windows' default console window

**Vérification :**
```cmd
git --version
```

## 👤 ÉTAPE 2 : Configurer Git (IMPORTANT)

**Ouvrir Git Bash ou CMD :**
```cmd
git config --global user.name "Votre Nom"
git config --global user.email "votre-email@example.com"
```

**Vérification :**
```cmd
git config --list
```

## 🔑 ÉTAPE 3 : Générer une clé SSH

**Ouvrir Git Bash (clic droit → Git Bash Here) :**
```bash
ssh-keygen -t ed25519 -C "votre-email@example.com"
```
- Appuyez sur Enter pour toutes les questions
- Optionnel : ajoutez un mot de passe

## 🔐 ÉTAPE 4 : Démarrer l'agent SSH (Version Windows)

**Dans Git Bash :**
```bash
ssh-agent
ssh-add C:\Users\[Votre-Utilisateur]\.ssh\id_ed25519
```

## 📋 ÉTAPE 5 : Copier la clé publique

**Dans Git Bash :**
```bash
cat C:\Users\[Votre-Utilisateur]\.ssh\id_ed25519.pub
```
- Copiez toute la sortie (commence par ssh-ed25519)

**OU dans CMD :**
```cmd
type C:\Users\[Votre-Utilisateur]\.ssh\id_ed25519.pub | clip
```
- La clé est directement dans le presse-papiers

## 🌐 ÉTAPE 6 : Ajouter la clé sur GitHub

1. Allez sur https://github.com/settings/keys
2. Cliquez sur **"New SSH key"**
3. **Title** : "PC de [Votre Nom]"
4. **Key** : Collez votre clé publique (Ctrl+V)
5. Cliquez sur **"Add SSH key"**

## ✅ ÉTAPE 7 : Tester la connexion

**Dans Git Bash :**
```bash
ssh -T git@github.com
```
Si vous voyez "Hi [votre-nom]! You've successfully authenticated", c'est bon !

---

# 🚀 Comment récupérer votre projet

## 📥 ÉTAPE 1 : Cloner le dépôt

```bash
git clone git@github.com:MaArem-974/Projet-Python.git
cd Projet-Python
```

## 🌿 ÉTAPE 2 : Créer leur branche

```bash
git checkout -b [leur-nom]
# Exemples :
git checkout -b nassur
git checkout -b anthony
```

## 🔄 ÉTAPE 3 : Mettre à jour depuis main

```bash
git checkout main
git pull origin main
```

## 🔀 ÉTAPE 4 : Revenir sur leur branche

```bash
git checkout [leur-nom]
git merge main
```

## 💾 ÉTAPE 5 : Travailler et sauvegarder

```bash
# Ajouter les fichiers
git add .

# Commit
git commit -m "description du travail"

# Push sur leur branche
git push origin [leur-nom]
```

---

# 🔄 Workflow quotidien

**Pour commencer à travailler :**
```bash
cd Projet-Python
git checkout [leur-nom]
git pull origin [leur-nom]
git merge main  # Récupérer les dernières mises à jour
```

**Pour finir :**
```bash
git add .
git commit -m "message clair"
git push origin [leur-nom]
```

---

# ⚠️ Commandes utiles

**Voir les branches :**
```bash
git branch -a
```

**Voir l'état :**
```bash
git status
```

**Voir les commits :**
```bash
git log --oneline
```

**Annuler un commit (dernier) :**
```bash
git reset --soft HEAD~1
```

---

# 🔧 Si ça ne marche pas

**Problème SSH-agent :**
- Utilisez Git Bash au lieu de CMD
- Ou utilisez HTTPS : `git clone https://github.com/MaArem-974/Projet-Python.git`

**Remplacer [Votre-Utilisateur] par votre nom d'utilisateur Windows :**
- Exemple : `C:\Users\Etudiant\.ssh\id_ed25519`

---

*Fin du tutoriel - Vos collaborateurs sont maintenant prêts !*
