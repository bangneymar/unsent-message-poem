# Strategy

## The poem

The entry is a single free-verse poem, 745 characters, told in the voice of
the unsent message itself — "I am the message you never sent." Giving the
draft a voice keeps the theme in every line (the judge's first criterion):
the poem is not about an unsent message from the outside, it *is* the
unsent message speaking.

## How it targets the judge's criteria, in order

1. **Theme.** Every stanza is the unsent message: typed at 2 a.m., re-read
   and softened, opened each morning and never sent. Nothing in the poem is
   about anything else.
2. **Feeling over explanation.** The poem never explains why the message
   stayed unsent. It shows the feeling through the act itself: the shaking
   thumb, the cursor blinking like a held breath, "miss you" edited down to
   "hope you're well", easy words sent to everyone else while the one true
   thing stays behind.
3. **Imagery that carries the feeling.** The cursor as a held breath, the
   draft opened "like a door you never walk through", the hand hovering over
   Send — each image is the hesitation made physical, not decoration.
4. **Rhythm and language.** Short, controlled lines; a plainspoken register
   that turns only at the end. The closing reveal — "I was never the words.
   I was the pause before them" — reframes the whole poem in two lines, and
   the final line ("Delete me, or send me. Just stop carrying me.") lands
   the turn: the message asks to be released.
5. **Originality.** The familiar sentiment ("I miss you, I'm sorry") is
   present only as the raw draft being censored, not as the poem's own
   voice. The fresh angle is the draft's point of view and its final
   request — not to be sent, but to stop being carried.

## The program

`main.py` (Python 3.13, standard library only) writes the poem, baked in as
a string constant, to `/output/entry.txt`. Deterministic by construction:
no network, no randomness, no clock. Verified locally with two runs
producing identical bytes.
