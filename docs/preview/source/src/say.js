let timer;
export function say(text){const el=document.querySelector('#say');el.textContent=text;el.classList.add('on');clearTimeout(timer);timer=setTimeout(()=>el.classList.remove('on'),2600)}
