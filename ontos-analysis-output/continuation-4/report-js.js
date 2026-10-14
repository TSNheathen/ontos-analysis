
const q=document.querySelector('#q'), status=document.querySelector('#kind'), severity=document.querySelector('#severity');
function filter(){let n=0;for(const card of document.querySelectorAll('.finding')){const show=card.textContent.toLocaleLowerCase('cs').includes(q.value.toLocaleLowerCase('cs'))&&(!status.value||card.dataset.kind===status.value)&&(!severity.value||card.dataset.severity===severity.value);card.hidden=!show;if(show)n++}document.querySelector('#count').textContent=n+' zobrazených nálezů'}
[q,status,severity].forEach(x=>x.addEventListener('input',filter));
function revealHash(){const el=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(el&&el.classList.contains('finding')){el.hidden=false;el.querySelector('details').open=true;el.scrollIntoView()}}
window.addEventListener('hashchange',revealHash);document.querySelector('#expand').onclick=()=>document.querySelectorAll('.finding:not([hidden]) details').forEach(d=>d.open=true);document.querySelector('#collapse').onclick=()=>document.querySelectorAll('.finding details').forEach(d=>d.open=false);filter();revealHash();
