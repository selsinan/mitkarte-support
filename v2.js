function showInvite() {
 const banner = document.querySelector('.invitation');
 const handle = /^#invite[/]([a-z0-9_]{3,24})$/.exec(location.hash)?.[1];
 banner.hidden = !handle;
 banner.querySelector('strong').textContent = handle ? '@' + handle : '';
 const open = banner.querySelector('#open');
 const legacy = banner.querySelector('#legacy');
 if (handle) legacy.href = 'mitkarte://friend/' + handle;
 else legacy.removeAttribute('href');
 if (handle) open.href = 'com.mitkarte.app://friend/' + handle;
 else open.removeAttribute('href');
 document.querySelectorAll('.languages a').forEach(link => link.hash = handle || document.getElementById(location.hash.slice(1)) ? location.hash : '');
}
showInvite();
addEventListener('hashchange', showInvite);
const $ = s => document.querySelector(s);
const reduced = matchMedia('(prefers-reduced-motion: reduce)');
document.querySelectorAll('header details').forEach(menu => {
 document.addEventListener('click', e => {
  if (!menu.contains(e.target) || e.target.closest('a')) menu.open = false;
 });
 menu.onkeydown = e => {
  if (e.key === 'Escape') { menu.open = false; menu.querySelector('summary').focus(); }
 };
});
let player, active;
function stop() {
 if (!active) return;
 player.pause();
 active.classList.remove('playing');
 active.setAttribute('aria-label',active.dataset.label);
 if(active.querySelector('span')) active.querySelector('span').textContent=active.dataset.label;
 active=null;
 delete document.body.dataset.line;
}
document.querySelectorAll('[data-sound]').forEach(button=>{
 button.dataset.label=button.getAttribute('aria-label');
 button.onclick=()=>{
  const same=active===button;
  stop();
  if(same) return;
  $('.error').textContent='';
  $('.stage video').pause();
  $('.idiom-film').pause();
  active=button;
  button.classList.add('playing');
  button.setAttribute('aria-label',document.body.dataset.stop);
  if(button.querySelector('span')) button.querySelector('span').textContent=document.body.dataset.stop;
  const queue=button.dataset.sound.split(' ');
  const audio=player=new Audio();
  function next(){
   if(player!==audio || active!==button) return;
   if(!queue.length) return stop();
   const key=queue.shift();
   document.body.dataset.line=key;
   audio.src='media/sound/'+key+'.mp3';
   audio.play().catch(()=>{
    if(player===audio && active===button){
     stop();
     $('.error').textContent=document.body.dataset.fail;
     setTimeout(()=>$('.error').textContent='',3500);
    }
   });
  }
  audio.onended=next;
  next();
 };
});
document.querySelectorAll('.flip').forEach(b=>b.onclick=()=>{
 const back=b.getAttribute('aria-pressed')==='false';
 b.setAttribute('aria-pressed',String(back));
 b.querySelector('.front').hidden=back;
 b.querySelector('.back').hidden=!back;
 const title=$('.deck').dataset[back?'back':'front'];
 b.querySelector('.turn span').textContent=title;
 b.setAttribute('aria-label',title+' · '+b.querySelector('span:not([hidden]) strong').textContent);
 b.querySelector('span:not([hidden])').setAttribute('aria-live','polite');
});
document.querySelectorAll('.answers button').forEach((b,i)=>b.onclick=()=>{
 const ok=i===1;
 document.querySelectorAll('.answers button').forEach(x=>x.className='');
 b.className=ok?'right':'wrong';
 $('#lumi').classList.toggle('sun',ok);
 $('#answer').textContent=$('#answer').dataset[ok?'yes':'hint'];
});
const scan=$('.scan');
const start=scan.textContent;
scan.onclick=()=>{
 const show=$('.paper article').hidden;
 $('.paper article').hidden=!show;
 $('.paper div').hidden=show;
 scan.setAttribute('aria-expanded',String(show));
 scan.textContent=show?scan.dataset.reset:start;
 stop();
};
const video=$('.stage video');
function scene(name,play){
 stop();
 video.pause();
 video.removeAttribute('src');
 video.poster='media/practice/'+name+'.webp';
 video.load();
 if(play){
  video.src='media/practice/'+name+'.mp4';
  video.play().catch(()=>{});
 }
}
document.querySelectorAll('[data-scene]').forEach(btn=>btn.onclick=()=>{
 document.querySelectorAll('[data-scene]').forEach(b=>{
  b.setAttribute('aria-pressed',String(b===btn));
  b.nextElementSibling.hidden=b!==btn;
 });
 scene(btn.dataset.scene,!reduced.matches);
});
$('.stage button').onclick=()=>scene($('[data-scene][aria-pressed=true]').dataset.scene,true);
$('.idiom-film').addEventListener('play', stop);
