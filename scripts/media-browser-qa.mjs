import assert from 'node:assert/strict';
import {writeFile} from 'node:fs/promises';
import {chromium} from 'playwright';
const base = process.env.G2_MEDIA_PREVIEW || 'http://127.0.0.1:1343';
const routes = JSON.parse(process.env.G2_MEDIA_ROUTES || '["/posts/media-browser-fixture/","/en/posts/media-browser-fixture/"]');
const browser = await chromium.launch(process.env.G2_CHROME ? {executablePath:process.env.G2_CHROME} : {});
const report = {browser:browser.version(),routes:[],videos:[],noJavaScript:[]};
try {
  for (const route of routes) {
    const page = await browser.newPage({viewport:{width:390,height:844}});
    const requests=[];page.on('request',r=>{if(new URL(r.url()).pathname.endsWith('.mp4'))requests.push(r.url());});
    assert.equal((await page.goto(base+route)).status(),200);
    await page.waitForTimeout(200);
    assert.equal(requests.length,0,'Video requested before interaction: '+route);
    const videos = page.locator('video');
    if (['/', '/en/'].includes(route)) {
      assert.equal(await page.locator('#featured-replay video').count(), 1);
      const destination = route + 'evidence/tray-replays/';
      assert.equal(await page.locator('#featured-replay figcaption a').getAttribute('href'), destination);
    }
    if (route.endsWith('/evidence/tray-replays/')) assert.equal(await videos.count(), 5);
    if (route.endsWith('/projects/piper-x-manipulation/')) assert.equal(await page.locator('[data-media-id="tray-dock"] video').count(), 1);
    for(let i=0;i<await videos.count();i++){
      const video=videos.nth(i);
      const attributes=await video.evaluate(v=>({controls:v.controls,autoplay:v.autoplay,preload:v.preload,playsinline:v.playsInline,poster:!!v.poster,tracks:[...v.querySelectorAll('track')].map(t=>({language:t.srclang,kind:t.kind,default:t.default}))}));
      assert.ok(attributes.controls && attributes.playsinline && attributes.poster);
      assert.equal(attributes.autoplay,false);assert.equal(attributes.preload,'none');
      assert.deepEqual(attributes.tracks.map(t=>t.language).sort(),['en','zh']);
      assert.ok(attributes.tracks.every(t=>t.kind==='captions'));assert.equal(attributes.tracks.filter(t=>t.default).length,1);
      assert.equal(attributes.tracks.find(t=>t.default).language,route.startsWith('/en/')?'en':'zh');
      await video.scrollIntoViewIfNeeded();await video.focus();
      assert.ok(await video.evaluate(v=>document.activeElement===v));
      await page.keyboard.press('Space');
      await page.waitForFunction(i=>{const v=document.querySelectorAll('video')[i];return !v.paused && v.currentTime>0;},i,{timeout:15000});
      await page.keyboard.press('Space');
      await page.waitForFunction(i=>document.querySelectorAll('video')[i].paused,i);
      const playback=await video.evaluate(async v=>{
        const duration=v.duration;const target=Math.min(duration*.6,duration-.1);
        await new Promise((resolve,reject)=>{const timer=setTimeout(()=>reject(Error('Seek timeout')),10000);v.addEventListener('seeked',()=>{clearTimeout(timer);resolve();},{once:true});v.currentTime=target;});
        for(const t of v.textTracks)t.mode='hidden';
        return {duration,currentTime:v.currentTime,target,videoWidth:v.videoWidth,videoHeight:v.videoHeight,error:v.error?.message||null};
      });
      await page.waitForFunction(i=>[...document.querySelectorAll('video')[i].querySelectorAll('track')].every(t=>t.readyState===2),i,{timeout:15000});
      const cues=await video.evaluate(v=>[...v.textTracks].map(t=>({language:t.language,cues:t.cues.length})));
      assert.ok(cues.every(t=>t.cues>0));assert.ok(Math.abs(playback.currentTime-playback.target)<.2,JSON.stringify(playback));assert.equal(playback.error,null);
      report.videos.push({route,index:i,...attributes,...playback,cues,keyboardPlayPause:true});
    }
    report.routes.push({route,preInteractionMp4Requests:0,videos:await videos.count()});await page.close();
    const context=await browser.newContext({javaScriptEnabled:false,viewport:{width:320,height:720}});const nojs=await context.newPage();await nojs.goto(base+route);const count=await nojs.locator('figure.evidence-media, figure.home-film').count();assert.ok(count>0);assert.ok(await nojs.locator('figcaption').first().innerText());report.noJavaScript.push({route,readableFigures:count});await context.close();
  }
  if(process.env.G2_MEDIA_REPORT)await writeFile(process.env.G2_MEDIA_REPORT,JSON.stringify(report,null,2));
  console.log(JSON.stringify(report,null,2));
}finally{await browser.close();}
