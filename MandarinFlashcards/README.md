# Mandarin Flashcards — Final Project

**Modern Software Engineering**  
**Student:** Juliana Lidya (林小蓮)  
**Student ID:** 111210552  
**Class:** 資工四
<br> [Website](https://julianalidya.github.io/_se/MandarinFlashcards/)

## Introduction

Mandarin Flashcards is a small web application for learning Traditional Chinese vocabulary. As an international student in Taiwan, I wanted a simple tool to help me review new words, their pronunciation (Pinyin), and English meanings.

## Main features

- Click a flashcard to reveal its Pinyin and English meaning.
- Move to the previous, next, or a random different card.
- Add new vocabulary and remove words from the collection.
- Save vocabulary in browser LocalStorage where available.

## Technologies

- HTML: page structure and form
- CSS: layout, colors, and responsive design
- JavaScript: array operations, events, DOM updates, and LocalStorage
- Git and GitHub: source code management
- GitHub Pages: planned static web deployment

No external packages, backend, account, or database are required. Vocabulary is saved only in the current browser; browser settings may prevent storage in local files.

## How to run

1. Extract the project folder.
2. Double-click **index.html** to open the web application in your browser.
3. Click the flashcard to reveal its answer.

## Project structure

- index.html: website structure
- style.css: page design
- script.js: vocabulary data and functionality
- README.md: project documentation

## How the code works

The vocabulary is stored in an array of objects. Each object has three properties: Chinese, Pinyin, and English meaning. The current index determines the displayed word. A Boolean variable controls whether the answer is hidden or shown.

The application handles clicks and form submission using JavaScript event listeners. Adding a word uses push(), and deleting a word uses splice(). The showCard() and showList() functions update the page. LocalStorage stores the vocabulary as JSON.

## Manual test plan

| Action | Expected result |
| --- | --- |
| Click flashcard | Pinyin and meaning become visible |
| Click again | Answer is hidden |
| Click Next / Previous | Another word is displayed |
| Click Shuffle | A different word is displayed |
| Add a new word | Word appears in the list and flashcard |
| Delete a word | Word is removed after confirmation |
| Reload page | Saved vocabulary is restored when storage is available |

## Deployment

Upload the four project files into a GitHub repository. In Settings → Pages, select deployment from the main branch and root folder. After GitHub finishes deploying, open the published website URL.

## Future improvements

Possible additions include flashcard categories, pronunciation audio and a vocabulary quiz.
