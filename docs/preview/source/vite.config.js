import {defineConfig} from 'vite';
import react from '@vitejs/plugin-react';
// PAGE=signup builds only that page, which is how the one-file preview is made
const pages={index:'index.html',signup:'signup/index.html',lesson:'lesson/index.html',project:'project/index.html'},one=process.env.PAGE;
export default defineConfig({base:'./',plugins:[react()],build:{assetsInlineLimit:0,modulePreload:false,rollupOptions:{input:one?{[one]:pages[one]}:pages}}});
