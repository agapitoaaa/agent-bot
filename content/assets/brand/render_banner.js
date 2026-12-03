const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2560,height:1440}});
await p.setContent('<body style="margin:0">'+fs.readFileSync('banner.svg','utf8')+'</body>');
await p.screenshot({path:'banner.png',clip:{x:0,y:0,width:2560,height:1440}});
await p.setViewportSize({width:1546,height:423});
await p.setContent('<body style="margin:0;width:1546px;height:423px;overflow:hidden"><div style="width:2560px;height:1440px;margin-left:-507px;margin-top:-508px">'+fs.readFileSync('banner.svg','utf8')+'</div></body>');
await p.screenshot({path:'banner_safe_preview.png'});await b.close()})()
