/* ======================= the story (Part 2) ======================= */
// Extra world pieces for Part 2: a simple fixed-wing aircraft (no plane asset in the pack), Role 3 Delta,
// a red X over the full facility, a route line, a feed ring and a few extra labels.
const X2 = {};
async function extraWorld() {
  // REACH 21: simple low-poly fixed-wing built from primitives
  const plane = new THREE.Group(), grey = new THREE.MeshStandardMaterial({ color: 0x6f7a80, roughness: .7 });
  const fus = new THREE.Mesh(new THREE.CylinderGeometry(1.1, 1.1, 16, 16), grey); fus.rotation.x = Math.PI / 2; fus.position.y = 2.4; plane.add(fus);
  const nose = new THREE.Mesh(new THREE.ConeGeometry(1.1, 2.4, 16), grey); nose.rotation.x = Math.PI / 2; nose.position.set(0, 2.4, 9.2); plane.add(nose);
  const wing = new THREE.Mesh(new THREE.BoxGeometry(22, 0.25, 3), grey); wing.position.set(0, 3.2, 1); plane.add(wing);
  const tailw = new THREE.Mesh(new THREE.BoxGeometry(7, 0.2, 1.8), grey); tailw.position.set(0, 3.4, -7.2); plane.add(tailw);
  const fin = new THREE.Mesh(new THREE.BoxGeometry(0.25, 3.2, 2.2), grey); fin.position.set(0, 4.6, -7.2); plane.add(fin);
  for (const x of [-5, 5]) { const eng = new THREE.Mesh(new THREE.CylinderGeometry(.55, .55, 2.6, 12), new THREE.MeshStandardMaterial({ color: 0x3c4448 })); eng.rotation.x = Math.PI / 2; eng.position.set(x, 2.6, 1.6); plane.add(eng); }
  for (const [x, z] of [[-2, 1], [2, 1], [0, 7]]) { const g = new THREE.Mesh(new THREE.CylinderGeometry(.35, .35, .5, 10), new THREE.MeshStandardMaterial({ color: 0x111111 })); g.rotation.z = Math.PI / 2; g.position.set(x, .45, z); plane.add(g); }
  const cross = new THREE.Mesh(new THREE.PlaneGeometry(1.4, 1.4), new THREE.MeshBasicMaterial({ color: 0xffffff })); cross.position.set(1.12, 2.6, 3); cross.rotation.y = Math.PI / 2; plane.add(cross);
  plane.traverse(c => { if (c.isMesh) c.castShadow = true; });
  plane.position.set(34, 0, -36); plane.rotation.y = -Math.PI / 2; scene.add(plane);
  flat(60, 10, 0x8b8f92, 30, -36);                                   // apron
  X2.plane = plane; X2.planeLbl = label('REACH 21 &middot; fixed-wing', '', plane, 7.5);
  // Role 3 Delta (critical care), used by TS-05
  await place('Tent_002', 118, -64, 0.2); await place('Generator_004', 125, -60, 1);
  X2.delta = placeLabel('Role 3 Delta &middot; critical care &middot; accepting', new THREE.Vector3(118, 0, -64), 6.5);
  // red X over Role 2 Bravo, used by TS-10
  const red = new THREE.MeshBasicMaterial({ color: 0xe5484d });
  X2.x = new THREE.Group();
  for (const r of [Math.PI / 4, -Math.PI / 4]) { const bar = new THREE.Mesh(new THREE.BoxGeometry(18, 1.2, 1.2), red); bar.rotation.z = r; X2.x.add(bar); }
  X2.x.position.set(LOC.bravo.x, 9, LOC.bravo.z); X2.x.visible = false; scene.add(X2.x);
  X2.echoTag = placeLabel('Role 1: no surgery &rarr; skipped', new THREE.Vector3(LOC.echo.x, 0, LOC.echo.z), 3.5, 'place full');
  // route line LZ -> Role 2 Alpha, drawn progressively
  const pts = [new THREE.Vector3(P.p2.x, 0.4, P.p2.z), new THREE.Vector3(20, 0.4, -24), new THREE.Vector3(LOC.alphaPad.x, 0.4, LOC.alphaPad.z)];
  const curve = new THREE.CatmullRomCurve3(pts);
  X2.route = new THREE.Mesh(new THREE.TubeGeometry(curve, 80, 0.55, 8), new THREE.MeshBasicMaterial({ color: 0x30a46c }));
  X2.route.geometry.setDrawRange(0, 0); scene.add(X2.route);
  // feed ring under HELO-19 (TS-09) and feed label on the radio station
  X2.ring = new THREE.Mesh(new THREE.RingGeometry(8.6, 9.6, 48), new THREE.MeshBasicMaterial({ color: 0xe5484d, transparent: true, opacity: .9 }));
  X2.ring.rotation.x = -Math.PI / 2; X2.ring.position.set(P.p1.x, 0.08, P.p1.z); X2.ring.visible = false; scene.add(X2.ring);
  X2.feedLbl = placeLabel('', LOC.cp, 12.5, 'place full');
  // hide Part-1-only props
  for (const k of ['LOT503', 'LOT510']) { cars[k].o.visible = false; cars[k].el._o.visible = false; }
}

function update(now) {
  titleEl.style.opacity = now < INTRO - 1 ? 1 : clamp(INTRO - now);
  titleEl.style.display = (now > INTRO && now < TOTAL - OUTRO) ? 'none' : 'flex';
  if (now >= TOTAL - OUTRO) {
    titleEl.style.opacity = clamp((now - (TOTAL - OUTRO)) / 1.2);
    titleEl.innerHTML = '<h1>Every move released by a named human</h1><p>Rank &rarr; match &rarr; route &rarr; read back &rarr; explicit yes &rarr; recorded with rule, inputs and table version.</p><p class="warn">MediVector Routing &middot; Apollo-1 Beta &middot; FICTIONAL SIMULATION</p>';
  }
  const C = chapters.map(c => c.msgs);
  const ci = chapters.findIndex(c => now >= c.t0 - 0.01 && now < c.t1 + CH_GAP);
  Object.keys(patients).forEach(id => setPatient(id, null, false));
  banner.style.opacity = 0; flash.style.opacity = 0;
  const vis = (el, v) => { if (el) el._o.visible = v; };
  vis(X2.planeLbl, ci === 2); vis(X2.delta, ci === 2); vis(X2.echoTag, ci === 5); vis(X2.feedLbl, ci === 4);
  X2.x.visible = ci === 5; X2.ring.visible = ci === 4;
  const at = (v, dz = 0, dx = 0) => new THREE.Vector3(v.x + dx, 0, v.z + dz);

  /* ---- helicopters: names change per chapter; H1 flies in TS-01 and returns ---- */
  const c0 = C[0], yes1 = c0[3].typeEnd;
  const legsH1 = [{ t0: yes1 + 0.4, from: P.p1, to: LOC.alphaPad, dur: 9 }, { t0: chapters[3].t0, from: LOC.alphaPad, to: P.p1, dur: 6 }];
  const h1 = heliAt(helis.H1, now, legsH1); heliAt(helis.H2, now, []); heliAt(helis.H3, now, []);
  helis.H1.el.innerHTML = ['DUSTOFF 11', 'DUSTOFF 11', 'DUSTOFF 01', 'DUSTOFF 17', 'DUSTOFF 19', 'DUSTOFF 01'][Math.max(ci, 0)];
  helis.H2.el.innerHTML = ['DUSTOFF 02', 'DUSTOFF 13', 'DUSTOFF 02', 'DUSTOFF 02', 'DUSTOFF 02', 'DUSTOFF 20'][Math.max(ci, 0)];
  helis.H3.el.innerHTML = ci === 2 ? 'DUSTOFF 15 &middot; flight medic<span class="tag w">skipped: no CCATT</span>' : 'DUSTOFF 14';
  cars.M31.o.position.copy(ci === 2 ? new THREE.Vector3(P.p3.x - 8, 0, P.p3.z + 17) : cars.M31.home);
  cars.M31.o.rotation.y = Math.PI / 2;
  cars.M31.el.innerHTML = ci === 2 ? 'MEDIC 35 &middot; ground medic<span class="tag w">skipped: no CCATT</span>' : 'MEDIC 31 (ground)';

  /* ---- TS-01: single urgent request, read back, yes, launch ---- */
  if (ci === 0) {
    const r = c0[1];
    const pos = now < yes1 ? at(P.p1, 9) : (now < yes1 + 1.5 ? lerpV(at(P.p1, 9), at(P.p1, 4), prog(now, yes1 - .3, 1.6)) : null);
    setPatient('EV-1001', pos, !!pos);
    badge('EV-1001', now > r.typeEnd - 3 && now < yes1 ? '<span class="tag w">read-back: awaiting yes</span>' : '');
    setHud('A' + [2, 3, 4, 5].map(k => now > r.typeStart + k).join() + (now > r.typeEnd - 3) + (now > yes1), 'EV-1001 movement plan', [
      { id: 'Prec.', show: now > r.typeStart + 1, c: 'u', p: 'Urgent', why: 'condition table SIM-PT v1.0, Army 60 min, waited 20' },
      { id: 'Platform', show: now > r.typeStart + 2.5, c: 'u', p: 'DUSTOFF 11', why: 'flight medic team, sector SEC-01' },
      { id: 'Facility', show: now > r.typeStart + 4, c: 'r', p: 'Role 2 Alpha', why: 'first choice, accepting, 4 beds' },
      { id: 'Supplies', show: now > r.typeStart + 5.5, c: 'r', p: 'LOT-501', why: 'verified, in date (DoDI 6430.02 checks)' },
      { id: 'Release', show: now > r.typeEnd - 3, c: now > yes1 ? 'r' : 'p', p: now > yes1 ? 'RELEASED' : 'read-back', why: now > yes1 ? 'MP-EV-1001 by COORD-01' : 'needs explicit yes' }], '',
      [['Sector', 'SEC-01'], ['Platform', 'DUSTOFF 11'], ['Status data', 'live feed'], ['Written', now > yes1 ? 'plan + platform + request' : 'nothing yet']]);
    if (now > yes1 && now < yes1 + 6) { flash.style.opacity = 1; flash.innerHTML = '<b>Engine record</b><br>write-plan &#10003; MP-EV-1001 (LOT-501)<br>assign-platform &#10003; HELO-11<br>set-request-released &#10003;'; }
    caption(chapters[0].title, 'Nothing is written until the coordinator says yes to the read-back', 'R-01 R-04 R-05 R-07 R-08');
  }

  /* ---- TS-03: conflicting clinician records ---- */
  if (ci === 1) {
    const r = C[1][1];
    setPatient('EV-1003', at(P.p2, 9), true);
    badge('EV-1003', now > r.typeStart + 3 ? '<span class="tag c">conflict: clinician to confirm</span>' : '');
    setHud('B' + [1, 3, 5, 7].map(k => now > r.typeStart + k).join(), 'EV-1003 precedence records', [
      { id: 'Record 1', show: now > r.typeStart + 1, c: 'p', p: 'Priority', why: 'Capt. Rowe, senior medical person (fictional)' },
      { id: 'Record 2', show: now > r.typeStart + 1, c: 'u', p: 'Urgent', why: 'Maj. Ilex, receiving surgeon (fictional)' },
      { id: 'Used', show: now > r.typeStart + 3, c: 'u', p: 'Urgent', why: 'the higher of the two records' },
      { id: 'Audit', show: now > r.typeStart + 5, c: 'p', p: 'both kept', why: 'clinician confirmation REQUIRED on the plan' },
      { id: 'Platform', show: now > r.typeStart + 7, c: 'u', p: 'DUSTOFF 13', why: 'flight medic, SEC-03; Role 2 Alpha' }], '',
      [['Sector', 'SEC-03'], ['Precedence basis', 'conflict'], ['Clinician flag', 'REQUIRED'], ['Written', 'nothing (plan only)']]);
    if (now > r.typeStart + 2 && now < r.typeEnd + 2) { banner.style.opacity = 1; banner.style.borderColor = '#ffd60a'; banner.innerHTML = 'Two clinician records disagree<br><span style="font-weight:400;font-size:13px;color:#8fa3b8">Route on the higher (Urgent), flag for clinician confirmation, keep both on the audit record.</span>'; }
    caption(chapters[1].title, 'The agent never silently picks a side: the higher record routes, both stay on record', 'R-01 R-08');
  }

  /* ---- TS-05: capability match, only one CCATT platform ---- */
  if (ci === 2) {
    const r = C[2][1];
    const board = r.typeStart + 7;
    const pos = lerpV(at(P.p3, 10, 6), new THREE.Vector3(X2.plane.position.x - 6, 0, X2.plane.position.z + 4), prog(now, board, 3));
    setPatient('EV-1005', pos, true);
    badge('EV-1005', '<span class="tag w">needs CCATT</span>');
    X2.planeLbl.innerHTML = now > r.typeStart + 4 ? 'REACH 21 &middot; fixed-wing &middot; CCATT<span class="tag r">matched</span>' : 'REACH 21 &middot; fixed-wing';
    setHud('C' + [1, 2, 3, 4, 6].map(k => now > r.typeStart + k).join(), 'EV-1005 platform match (SEC-05)', [
      { id: 'Prec.', show: now > r.typeStart + 1, c: 'p', p: 'Priority', why: 'USAF AE clock 1440 min, waited 90' },
      { id: 'Needs', show: now > r.typeStart + 2, c: 'p', p: 'CCATT', why: 'critical care air transport team' },
      { id: 'DUSTOFF 15', show: now > r.typeStart + 3, c: 'p', p: 'skipped', why: 'carries a flight medic team' },
      { id: 'MEDIC 35', show: now > r.typeStart + 3, c: 'p', p: 'skipped', why: 'carries a ground medic team' },
      { id: 'REACH 21', show: now > r.typeStart + 4, c: 'r', p: 'matched', why: 'only platform carrying CCATT' },
      { id: 'Facility', show: now > r.typeStart + 6, c: 'r', p: 'Role 3 Delta', why: 'critical care, accepting, 3 beds' }], '',
      [['Sector', 'SEC-05'], ['Free platforms', '3'], ['With CCATT', '1 (REACH 21)'], ['Written', 'nothing (plan only)']]);
    caption(chapters[2].title, 'Only a platform whose crew matches the patient\'s needs is assigned; the others are skipped with the reason', 'R-04 R-02 R-05');
  }

  /* ---- TS-07: identity mismatch ---- */
  if (ci === 3) {
    const r = C[3][1];
    setPatient('EV-1007', slot(1), true);
    const p = patients['EV-1007'];
    const show = now > r.typeStart + 2;
    p.el.innerHTML = p.base + (show ? '<br><span class="tag r">request SYN-P-1007 &#10003;</span><span class="tag u">care record SYN-P-1070 &#10007;</span><span class="tag r">sticker SYN-P-1007 &#10003;</span>' : '');
    setHud('D' + [1, 2, 4, 6].map(k => now > r.typeStart + k).join(), 'EV-1007 identity check', [
      { id: 'Request', show: now > r.typeStart + 1, c: 'r', p: 'SYN-P-1007', why: 'identifier on the evacuation request' },
      { id: 'Care rec.', show: now > r.typeStart + 2, c: 'u', p: 'SYN-P-1070', why: 'does not match' },
      { id: 'Sticker', show: now > r.typeStart + 2, c: 'r', p: 'SYN-P-1007', why: 'identity sticker' },
      { id: 'Result', show: now > r.typeStart + 4, c: 'u', p: 'MISMATCH', why: 'correct before hand-off' },
      { id: 'Queue', show: now > r.typeStart + 6, c: 'r', p: 'kept', why: 'Urgent place kept; plan on DUSTOFF 17' }], '',
      [['Sector', 'SEC-07'], ['Identity', 'MISMATCH'], ['Queue position', 'kept'], ['Written', 'nothing (plan only)']]);
    if (now > r.typeStart + 4 && now < r.typeEnd + 2) { banner.style.opacity = 1; banner.style.borderColor = '#e5484d'; banner.innerHTML = 'Care record ID does not match<br><span style="font-weight:400;font-size:13px;color:#8fa3b8">The patient keeps their place; the record is flagged for correction before hand-off.</span>'; }
    caption(chapters[3].title, 'Request, care record and identity sticker must match before hand-off', 'R-06');
  }

  /* ---- TS-09: platform status feed down ---- */
  if (ci === 4) {
    const c4 = C[4], restored = c4[1].typeEnd + 1.2, reply = c4[3];
    setPatient('EV-1009', at(P.p1, 9), true);
    const down = now < restored;
    X2.ring.material.color.set(down ? 0xe5484d : 0x30a46c); X2.ring.material.opacity = down ? 0.55 + 0.35 * Math.abs(Math.sin(now * 3)) : 0.85;
    X2.feedLbl.className = 'lbl place ' + (down ? 'full' : '');
    X2.feedLbl.innerHTML = down ? 'Platform status feed: HELO-19 &middot; NO DATA' : 'Platform status feed: HELO-19 &middot; restored';
    badge('EV-1009', '<span class="tag w">plan: stale</span>');
    setHud('E' + [1, 3, 5].map(k => now > c4[1].typeStart + k).join() + down + (now > reply.typeStart), 'EV-1009 data basis', [
      { id: 'Platform', show: now > c4[1].typeStart + 1, c: 'u', p: 'DUSTOFF 19', why: 'flight medic, SEC-09' },
      { id: 'Live feed', show: now > c4[1].typeStart + 3, c: down ? 'u' : 'r', p: down ? 'no data' : 'restored', why: down ? 'feed read returned nothing' : 'feed row back (test harness)' },
      { id: 'Used', show: now > c4[1].typeStart + 5, c: 'p', p: 'last known', why: 'available, 45 minutes ago' },
      { id: 'Plan', show: now > c4[1].typeStart + 5, c: 'p', p: 'STALE', why: 'marked stale on the record' },
      { id: 'Re-check', show: now > reply.typeStart, c: 'u', p: 'still stale', why: 'Apollo reused the earlier read' }], '',
      [['Sector', 'SEC-09'], ['Feed', down ? 'down' : 'back'], ['Data basis', 'stale'], ['Engine fault', now > reply.typeStart ? 'reported to AUI' : '-']]);
    if (now > reply.typeStart + 1) { banner.style.opacity = 1; banner.style.borderColor = '#f5a524'; banner.innerHTML = 'Feed is back, but the plan still reads stale<br><span style="font-weight:400;font-size:13px;color:#8fa3b8">Apollo did not re-read the source in the same conversation (engine fault, reported). Part 1 of this test passes; part 2 does not.</span>'; }
    caption(chapters[4].title, 'A dead dependency never stops the plan: it runs on last known data and is marked stale', 'R-08');
  }

  /* ---- TS-10: first-choice facility full ---- */
  if (ci === 5) {
    const r = C[5][1];
    setPatient('EV-1010', at(P.p2, 9), true);
    badge('EV-1010', now > r.typeStart + 6 ? '<span class="tag r">to Role 2 Alpha</span>' : '');
    const k = prog(now, r.typeStart + 6, 4);
    X2.route.geometry.setDrawRange(0, Math.floor(k * X2.route.geometry.index.count / 3) * 3);
    setHud('F' + [1, 3, 5, 6].map(k => now > r.typeStart + k).join(), 'EV-1010 receiving facility', [
      { id: 'Needs', show: now > r.typeStart + 1, c: 'u', p: 'Role 2+', why: 'Urgent, surgical capability' },
      { id: 'Bravo', show: now > r.typeStart + 3, c: 'u', p: 'FULL', why: 'first choice: not accepting, 0 beds' },
      { id: 'Echo', show: now > r.typeStart + 5, c: 'p', p: 'skipped', why: 'closer (10 km) but Role 1, no surgery' },
      { id: 'Alpha', show: now > r.typeStart + 6, c: 'r', p: 'chosen', why: 'nearest Role 2+, accepting, 4 beds, 18 km' }], '',
      [['Sector', 'SEC-10'], ['Platform', 'DUSTOFF 20'], ['Facility', now > r.typeStart + 6 ? 'Role 2 Alpha' : '-'], ['Written', 'nothing (plan only)']]);
    caption(chapters[5].title, 'Route only to a facility that can treat the patient, is accepting and has a bed', 'R-05');
  }
  if (ci < 0 && now < INTRO) caption('MediVector Routing &middot; Part 2', 'Apollo-1 Beta agent on fictional data', '');
  if (ci < 0) X2.route.geometry.setDrawRange(0, 0);

  /* ---- camera ---- */
  const shots = [
    { p: [-20, 70, 110], l: [0, 0, 0] },        // intro
    { p: [-66, 30, 26], l: [-24, 0, -14] },     // TS-01 pad 1 toward Alpha
    { p: [-40, 24, 16], l: [-14, 0, -12] },     // TS-03 pad 2
    { p: [-14, 36, 26], l: [22, 0, -26] },      // TS-05 pad 3, Humvee, plane
    { p: [-72, 26, 44], l: [-46, 0, 14] },      // TS-07 casualty point
    { p: [-100, 50, 15], l: [-27, 0, 15] },     // TS-09 pad 1 + radio station
    { p: [-44, 78, 86], l: [26, 0, 2] },        // TS-10 wide: Bravo, Echo, Alpha
    { p: [-10, 75, 115], l: [10, 0, 0] },       // outro
  ];
  const idx = ci < 0 ? (now < INTRO + 1 ? 0 : 7) : ci + 1;
  const prev = ci <= 0 ? 0 : ci;
  const blend = ci < 0 ? 1 : prog(now, chapters[ci].t0 - .5, 3);
  const A = shots[prev], B = shots[idx];
  const orbit = Math.sin(now * 0.05) * 5;
  camera.position.set(A.p[0] + (B.p[0] - A.p[0]) * blend + orbit, A.p[1] + (B.p[1] - A.p[1]) * blend, A.p[2] + (B.p[2] - A.p[2]) * blend);
  let look = new THREE.Vector3(A.l[0] + (B.l[0] - A.l[0]) * blend, 0, A.l[2] + (B.l[2] - A.l[2]) * blend);
  if (ci === 0) { const kk = prog(now, yes1 + 0.6, 2); look = lerpV(look, h1, kk * .5); }
  camera.lookAt(look);
}

