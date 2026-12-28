// Only for the preview. It waits a moment, like a real signal, and sends nothing anywhere.
let fail=false;
document.querySelector('#fail').onclick=e=>{fail=!fail;e.target.setAttribute('aria-pressed',fail);e.target.textContent=fail?'Back to normal':'Show a failed sign-up'};
export const send=()=>new Promise((ok,no)=>setTimeout(()=>fail?no():ok(),900));
