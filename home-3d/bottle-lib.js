/* focus. bottle model: Aston BTL75PETCC jar, 140x50 mm label, size 0 capsules, flip-top cap */
function makeBottle(labelTex){
 const G=new THREE.Group();
 const rB=2.275,rN=1.845;
 /* PET jar: base fillet, straight wall, round shoulder, support ring, threaded neck */
 const P=[];const v=(r,y)=>P.push(new THREE.Vector2(r,y));
 v(0,.06);v(1.4,.03);
 for(let i=0;i<=10;i++){const a=i/10*Math.PI/2;v(rB-.25+Math.sin(a)*.25,.25-Math.cos(a)*.25+.01)}
 v(rB,6.0);
 for(let i=1;i<=14;i++){const a=i/14*Math.PI/2;v(rN+.13+(rB-rN-.13)*Math.cos(a),6.0+Math.sin(a)*.62)}
 v(rN+.13,6.66);v(rN+.22,6.68);v(rN+.22,6.8);v(rN,6.82);
 for(let i=0;i<4;i++){const y=6.95+i*.21;v(rN,y);v(rN+.07,y+.06);v(rN+.07,y+.1);v(rN,y+.16)}
 v(rN,7.75);v(rN-.09,7.75);
 const glass=new THREE.MeshPhysicalMaterial({color:0xffffff,roughness:.04,metalness:0,transmission:1,thickness:.09,ior:1.57,
   attenuationColor:new THREE.Color(0xdfe6e4),attenuationDistance:2.5,specularIntensity:1,clearcoat:.4,clearcoatRoughness:.04,envMapIntensity:1.1});
 const jar=new THREE.Mesh(new THREE.LatheGeometry(P,128),glass);jar.renderOrder=2;G.add(jar);

 /* capsules: size 0 (21.7 x 7.6 mm), clear HPMC shell over cream-brown powder */
 const capMat=new THREE.MeshPhysicalMaterial({color:new THREE.Color(0xc4a272).convertSRGBToLinear(),roughness:.5,clearcoat:1,clearcoatRoughness:.14,envMapIntensity:.7});
 const cg=new THREE.CapsuleGeometry(.375,1.42,10,20);
 const N=36,inst=new THREE.InstancedMesh(cg,capMat,N);inst.castShadow=true;
 const d=new THREE.Object3D();let s=11;const rnd=()=>(s=s*16807%2147483647)/2147483647;const placed=[];
 const layers=[.46,1.2,1.95,2.7,3.45,4.2,4.95,5.62];
 for(let i=0;i<N;i++){let ok=false,t=0,ax;
  while(!ok&&t<600){t++;
   const L=layers[Math.floor(rnd()*layers.length)],a=rnd()*6.283,r=Math.sqrt(rnd())*1.25;
   d.position.set(Math.cos(a)*r,L+(rnd()-.5)*.25,Math.sin(a)*r);
   d.rotation.set((rnd()-.5)*.5,rnd()*6.283,Math.PI/2+(rnd()-.5)*.6);d.updateMatrix();
   ax=new THREE.Vector3(0,.71,0).applyEuler(d.rotation);const e1=d.position.clone().add(ax).multiplyScalar(1),e2=d.position.clone().sub(ax);
   const tip=ax.clone().multiplyScalar(1.53);const t1=d.position.clone().add(tip),t2=d.position.clone().sub(tip);
   const mid=d.position;
   ok=[t1,t2].every(e=>Math.hypot(e.x,e.z)<1.86&&e.y>.42&&e.y<5.95)&&
      !placed.some(p=>{for(const k of[-1,-.5,0,.5,1])for(const j of[-1,-.5,0,.5,1]){const a1=p.c.clone().addScaledVector(p.ax,k),b1=mid.clone().addScaledVector(ax,j);if(a1.distanceTo(b1)<.74)return true}return false});
  }
  if(ok){placed.push({c:d.position.clone(),ax:ax.clone()});inst.setMatrixAt(i,d.matrix)}else{d.scale.set(0,0,0);d.updateMatrix();inst.setMatrixAt(i,d.matrix);d.scale.set(1,1,1)}
 }
 G.add(inst);

 /* label: matte paper, 140 mm on a 143 mm circumference, so a 3 mm gap sits at the back */
 const span=Math.PI*2*140/(Math.PI*45.5);
 const label=new THREE.Mesh(new THREE.CylinderGeometry(rB+.014,rB+.014,5.0,256,1,true,-span/2,span),
   new THREE.MeshStandardMaterial({map:labelTex,roughness:.86,metalness:0,envMapIntensity:.5}));
 label.position.y=.62+2.5;label.castShadow=true;label.receiveShadow=true;G.add(label);

 /* flip-top cap: 42 x 20 mm, lid seam, front thumb notch */
 {const rc=2.12,y0=6.52,h=2.02;const C=[];const w=(r,y)=>C.push(new THREE.Vector2(r,y));
  w(rN+.2,y0+.02);w(rc-.03,y0);w(rc,y0+.04);w(rc,y0+h-.48);w(rc-.025,y0+h-.46);w(rc-.025,y0+h-.42);w(rc,y0+h-.40);w(rc,y0+h-.16);
  for(let i=1;i<=8;i++){const a=i/8*Math.PI/2;w(rc-.16+Math.cos(a)*.16,y0+h-.16+Math.sin(a)*.16)}
  w(0,y0+h);
  const g=new THREE.LatheGeometry(C,256);const p=g.attributes.position;
  for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i);const ang=Math.atan2(x,z);const rr=Math.hypot(x,z);
   const top=y0+h;if(Math.abs(ang)<.36&&rr>rc-.42&&y>top-.7){
    const f=Math.cos(ang/.36*Math.PI/2)**2;
    const ny=Math.min(y,top-.34*f-(rr<rc-.2?0:0));
    const k=1-.05*f*Math.min(1,(y-(top-.7))/.35);
    p.setX(i,x*k);p.setZ(i,z*k);p.setY(i,ny)}}
  g.computeVertexNormals();
  const cap=new THREE.Mesh(g,new THREE.MeshPhysicalMaterial({color:new THREE.Color(0xf3f1ec).convertSRGBToLinear(),roughness:.42,clearcoat:.35,clearcoatRoughness:.35,envMapIntensity:.75}));
  cap.castShadow=true;cap.receiveShadow=true;G.add(cap);
  const ao=document.createElement('canvas');ao.width=4;ao.height=64;const ag=ao.getContext('2d');const lg=ag.createLinearGradient(0,0,0,64);lg.addColorStop(0,'rgba(0,0,0,.28)');lg.addColorStop(1,'rgba(0,0,0,0)');ag.fillStyle=lg;ag.fillRect(0,0,4,64);
  const aom=new THREE.Mesh(new THREE.CylinderGeometry(rc-.01,rB-.05,.35,128,1,true),new THREE.MeshBasicMaterial({map:new THREE.CanvasTexture(ao),transparent:true,depthWrite:false}));aom.position.y=y0-.17;G.add(aom);}
 return G;
}
