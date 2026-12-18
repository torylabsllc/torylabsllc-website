const buttons=document.querySelectorAll('button')
buttons.forEach((b,i)=>b.onclick=()=>{
 buttons.forEach(v=>v.setAttribute('aria-pressed',v===b))
 document.querySelectorAll('.card').forEach(c=>c.hidden=i>0&&+c.dataset.state!==2-i)
})
const canvas=document.querySelector('canvas'),ctx=canvas.getContext('2d')
function render(){
 const w=canvas.clientWidth,h=canvas.clientHeight,m=w<=740,d=Math.min(2,devicePixelRatio)
 canvas.width=w*d;canvas.height=h*d;ctx.scale(d,d)
 const W=m?w*1.35:w*.68,H=m?225:h,X=w-W,Y=h-H
 const fade=ctx.createLinearGradient(X,0,w,0)
 fade.addColorStop(0,'transparent');fade.addColorStop(.32,'#91fa4655');fade.addColorStop(.64,'#baff65');fade.addColorStop(1,'#80f72a99')
 ctx.fillStyle=fade
 for(let j=0;j<=92;j++){
 let v=j/92
 ctx.globalAlpha=.34+.66*Math.pow(Math.cos(v*5),2)
 ctx.beginPath()
 for(let i=0;i<=180;i++){
 let u=i/180,x=X+u*W,y=Y+H*(.53+.34*(v-.5)+.245*Math.sin(7.6*u+v*2.3-1.25)+.10*Math.cos(13*u-4*v)+.044*Math.sin(22*u+v*4))
 let r=(m?.87:1.35)*(.66+.38*Math.sin(u*10+v*4)**2)
 ctx.moveTo(x+r,y);ctx.arc(x,y,r,0,6.29)
 }
 ctx.fill()
 }
}
render();window.addEventListener('resize',render)
