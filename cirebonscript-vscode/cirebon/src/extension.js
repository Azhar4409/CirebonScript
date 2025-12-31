const vscode = require('vscode');

const KEYWORDS = [
  { word: 'sing', doc: 'Mulai statement' },
  { word: 'tulis', doc: 'Statement tulis/output' },
  { word: 'ari', doc: 'Assignment/variable' },
  { word: 'beli', doc: 'Statement beli/action' },
  { word: 'wis', doc: 'Akhir statement' }
];

function activate(context) {
  console.log('CirebonScript aktif');

  // ===== Autocomplete =====
  const provider = vscode.languages.registerCompletionItemProvider(
    'cirebon',
    {
      provideCompletionItems(document, position) {
        return KEYWORDS.map(k => {
          const item = new vscode.CompletionItem(k.word, vscode.CompletionItemKind.Keyword);
          item.detail = k.doc;
          return item;
        });
      }
    },
    ...KEYWORDS.map(k => k.word[0]) // trigger tiap huruf pertama keyword
  );

  // ===== Hover info =====
  const hoverProvider = vscode.languages.registerHoverProvider('cirebon', {
    provideHover(document, position) {
      const wordRange = document.getWordRangeAtPosition(position);
      const word = document.getText(wordRange);
      const kw = KEYWORDS.find(k => k.word === word);
      if (kw) return new vscode.Hover(`**${kw.word}**: ${kw.doc}`);
    }
  });

  context.subscriptions.push(provider, hoverProvider);

  // ===== Auto-reload grammar (partial) =====
  const fs = require('fs');
  const path = require('path');
  const grammarPath = path.join(__dirname, 'syntaxes', 'cirebon.tmLanguage.json');

  fs.watch(grammarPath, (eventType) => {
    if (eventType === 'change') {
      vscode.window.showInformationMessage('Grammar CirebonScript updated! Reload editor tab untuk melihat perubahan.');
    }
  });
}

function deactivate() {}

module.exports = { activate, deactivate };
