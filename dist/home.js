const nav = document.querySelector('details')
const narrow = matchMedia('(max-width:740px)')
function layout(){nav.open = !narrow.matches}
layout()
narrow.addEventListener('change',layout)
document.addEventListener('click', e => {
  if(narrow.matches && !e.target.closest('summary')) nav.open=false
})
document.addEventListener('keydown', e => {
  if(e.key==='Escape' && narrow.matches && nav.open){
    nav.open=false
    nav.querySelector('summary').focus()
  }
})
const filters = document.querySelectorAll('#projects button')
filters.forEach((button,index)=>button.onclick=()=>{
  filters.forEach(b=>b.setAttribute('aria-pressed',b===button))
  document.querySelectorAll('.card').forEach(card=>card.hidden=index>0 && +card.dataset.state!==2-index)
})
const tunnel = document.querySelector('.tunnel')
if(tunnel){
  for(let i=0;i<26;i++){
    const ring=document.createElement('i')
    ring.style.cssText='transform:rotate('+i*9+'deg) scale('+Math.pow(.922,i)+');opacity:'+Math.sin((i+1)*Math.PI/28)
    tunnel.append(ring)
  }
  const motion=matchMedia('(prefers-reduced-motion: reduce)')
  function scroll(){
    if(motion.matches)return
    const y=scrollY
    tunnel.style.transform='rotate('+y*.064+'deg)'
    if(y<innerHeight*1.5)document.querySelector('.orb').style.translate='0 '+y*.24+'px'
  }
  addEventListener('scroll',scroll,{passive:true})
  scroll()
}
