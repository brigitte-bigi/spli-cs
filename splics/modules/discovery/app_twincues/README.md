This package implements the SPPAS spin-off TwinCueS web application following a
Model–View–Controller (MVC) architecture.

- **splicsTwinCueSResponseRecipe** is the single *HTTP transport layer* recipe,
  for the welcome page `twincues.html` and the conversion pages
  `twincues_<hex>.html`. There is no separate launcher: a language having
  reached the controller (welcome form, or conversion form) is the only
  thing distinguishing the conversion state from the welcome one -- the
  application is stateless (no session: nothing of the user is kept between
  two requests), so this distinction cannot rely on anything else.

- **splicsTwinCueSController** represents the *MVC controller*.
  It manages the application logic: dispatching the received word and/or cue
  to the model, and invoking the view to build the HTML fragment of the result.
  `handle_convert()` is used identically whether the language arrives alone
  (from the welcome form) or together with a word/cue (from the "Validate"
  button).

- **splicsTwinCueSView** is the *View* component responsible for building the static
  and dynamic HTML structure (head, header, body, footer, scripts) using
  WhakerPy's HTMLTree utilities. It shows **splicsTwinCueSWelcomeView** while
  `record.lang` is `None`, and **splicsTwinCueSPageView** (word/cue textareas,
  piano and result) once a language is known.

- **splicsTwinCueSModel** dispatches to two conversion models:
  **splicsWord2CuesModel** (word -> cue) and **splicsCues2WordsModel** (cue -> word(s)).

Pages: `twincues.html` and `twincues_<hex>.html`, in two states.
- Welcome (no language chosen): intro, and a plain GET form choosing the
  language. Submitting it navigates to `twincues_<hex>.html?lang=xxx`, a name
  drawn at random by `splicsHTMLTag.page_random()` -- a real page reload,
  since the whole layout changes; only the accessibility parameters are
  added to that navigation client-side (same mechanism as the menu links).
  A language received on `twincues.html` itself is ignored: a robot which
  knows only this name never triggers the per-language processing.
- Conversion (a language is known): a hidden field carries that language
  forward, one textarea holds the "word", the other the "cue" (a sequence
  of keys). A Whakerexa **KeyPiano** (see
  `whakerexa/wexa_statics/js/extras/keypiano/`) lets the shape and position
  of each key be composed by clicking rather than typed by hand. The two
  textareas are mutually exclusive: typing in one, or composing a cue with
  the piano, clears the other -- KeyPiano dispatches a real `input` event on
  every change it makes, precisely so this listener (and any other relying
  on `input`) reacts the same way to a piano click as to a keystroke.
  Clicking "Validate" posts the form to the same page, the accessibility
  parameters added to its action -- a real page reload: the whole page is
  created again, with the result section.
