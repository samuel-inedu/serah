# The new front page, as a preview

This is a design to look at. The live site doesn't use any of it yet.

- See it at https://samuel-inedu.github.io/serah/docs/preview/
- See the sign-up page at https://samuel-inedu.github.io/serah/docs/preview/signup/. It's a design only. It creates no accounts, and sends and saves nothing.
- The page people open is `docs/preview/index.html`. A tool called Vite makes it from the files in this folder.
- The layout, colours and fonts follow the owner's own Plugsy site.
- The programs on the lesson pictures show what the real projects print. They're in `src/data.json`.
- The halfway numbers behind the "See it halfway" button are examples.

To change it:

```
npm ci
npx vite build --outDir .. --emptyOutDir=false
```

Then delete the old files in `docs/preview/assets/`.
