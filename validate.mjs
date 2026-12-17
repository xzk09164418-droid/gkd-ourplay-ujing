import fs from 'node:fs';
import assert from 'node:assert/strict';
import {Selector, Transform} from './selector-check/node_modules/@gkd-kit/selector/kotlin/gkd-selector.mjs';
const subs=JSON.parse(fs.readFileSync(new URL('./ourplay.gkd.json',import.meta.url)));
const groups=subs.apps[0].groups.filter(g=>g.key===2026101101);
assert.equal(groups.length,1);
assert.ok(!subs.apps[0].groups.some(g=>g.key===2026101102));
const transform=Transform.Companion.multiplatformBuild(
  (n,k)=>{const t=n.current ?? n; return t.attr ? t.attr[k] : t[k];}, ()=>null, n=>n.attr.name,
  n=>n.children, n=>n.parent ?? null);
// Parse both subscriptions and check the swipe-ad selector against small synthetic trees.
const ujing=JSON.parse(fs.readFileSync(new URL('./ujing.gkd.json',import.meta.url)));
let count=0;
for (const document of [subs,ujing]) {
  for (const app of document.apps) for (const group of app.groups) {
    for (const rule of group.rules) {
      for (const key of ['matches','excludeMatches','anyMatches']) {
        for (const expr of [rule[key] ?? []].flat()) {
          assert.ok(Selector.Companion.parse(expr));
          count++;
        }
      }
    }
  }
}
function query(root) {
  const selector=Selector.Companion.parse(groups[0].rules[0].matches[0]);
  return transform.querySelectorAllArray(root,selector);
}
function node(name, attr={}, children=[]) {
  const n={attr:{name,id:null,visibleToUser:true,childCount:children.length,...attr},children};
  children.forEach((child,index)=>{child.parent=n; child.attr.index=index;});
  return n;
}
function example(swipe, visible=true, extra=false) {
  const title=node('TextView',{text:swipe?'上滑/点击了解更多内容':'首页'});
  const icon=node('ImageView',{visibleToUser:visible});
  const first=node('FrameLayout',{},[node('LinearLayout',{},[node('LinearLayout',{},[title])])]);
  const close=node('FrameLayout',{},extra?[icon,node('TextView')]:[icon]);
  return {root:node('FrameLayout',{},[first,close]), icon};
}
const positive=example(true);
const hits=query(positive.root);
assert.equal(hits.length,1);
assert.equal(hits[0],positive.icon);
for(const {root} of [example(false),example(true,false),example(true,true,true)]) {
  assert.equal(query(root).length,0);
}
const permission=subs.apps[0].groups.find(g=>g.key===2026101103);
assert.equal(permission.enable,false);
console.log('Parsed '+count+' selectors. Positive and negative synthetic checks passed.');

