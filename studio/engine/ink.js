// The drawn look for 3D: two flat tones, one hard shadow, ink lines found from shape edges. One draw writes colour and shape together.
import * as T from 'three';
export const SUN = { dir: { value: new T.Vector3(-.5, .75, .6).normalize() }, shade: { value: new T.Color('#6a5f9c') }, tint: { value: new T.Color('#ffffff') }, rim: { value: new T.Color('#9db4ff') }, rimAmt: { value: 1 }, lampP: { value: [0, 0, 0, 0, 0, 0].map(() => new T.Vector3()) }, lampC: { value: [0, 0, 0, 0, 0, 0].map(() => new T.Color(0)) }, lampR: { value: [1, 1, 1, 1, 1, 1] }, dk: { value: new T.Vector3(-999, .25, .13) } };
let nid = 40; const white = new T.DataTexture(new Uint8Array([255, 255, 255, 255]), 1, 1); white.colorSpace = T.SRGBColorSpace; white.needsUpdate = true;
// options: color, map, tones (posterise the map), normalMap, bump, shade 0..1 (how dark the shadow gets), cut (alpha test), flat (unlit), line (0 = no inner lines), id
export function cel3(o = {}) { const m = new T.ShaderMaterial({ glslVersion: T.GLSL3, defines: o.rp ? { HAS_RP: 1 } : {}, lights: true, side: o.side ?? T.FrontSide, transparent: false, uniforms: T.UniformsUtils.merge([T.UniformsLib.lights, { col: { value: new T.Color(o.color || '#ffffff').multiplyScalar(o.gain || 1) }, useMap: { value: o.map ? 1 : 0 }, tones: { value: o.tones || 0 }, useN: { value: o.normalMap ? (o.bump ?? 1) : 0 }, dark: { value: o.shade ?? 1 }, cut: { value: o.cut || 0 }, flat_: { value: o.flat ? 1 : 0 }, idv: { value: ((o.id ?? nid++) % 250) / 255 }, inner: { value: o.line ?? 1 }, thr: { value: o.thr ?? .12 }, solid: { value: o.solid ? 1 : 0 }, rep: { value: new T.Vector2(...(o.repeat || [1, 1])) }, lumLine: { value: o.lumLine || 0 }, shiny: { value: o.shiny || 0 }, face: { value: o.face ? 1 : 0 }, stencil: { value: 0 }, box: { value: new T.Vector3(...(o.box || [0, 0, 1])) }, eyeZ: { value: o.mark ? o.mark.eye[2] : 0 }, eyeP: { value: new T.Vector3(...(o.mark ? o.mark.eye : [0, 0, 0])) }, lineN: { value: o.lineN ?? .8 }, uni: { value: o.uniform ? 1 : 0 }, uniB: { value: new T.Color(o.uniform?.yoke || '#aaaaaa') }, uniC: { value: new T.Color(o.uniform?.belt || '#2a2230') }, uniY: { value: new T.Vector4(...(o.mark ? [o.mark.chest[1] + (o.uniform?.dy || 0), o.mark.waist[1], .036, .03] : [1.4, 1, .03, .03])) }, under: { value: o.under ? 1 : 0 }, pull: { value: o.pull || 0 }, uPC: { value: new T.Vector3() }, uPD: { value: new T.Vector3() }, uPR: { value: .2 }, mkN: { value: o.lines?.length || 0 }, mk: { value: [...Array(14)].map((_, i) => new T.Vector4(...(o.lines?.[i] || [0, 0, 0, 0]))) }, hasTag: { value: o.tag ? 1 : 0 }, neckY: { value: o.mark ? o.mark.neck[1] : 0 } }]), vertexShader: `
#define USE_UV
${''}#include <common>
#include <skinning_pars_vertex>
#include <shadowmap_pars_vertex>
#ifdef HAS_RP
attribute vec3 rp;
#endif
out vec3 vO; out vec3 vN; out vec3 vP; out vec2 vU; out vec3 vW; uniform vec3 uPC, uPD; uniform float uPR, pull;
void main(){ vU = uv; 
#ifdef HAS_RP
 vO = rp;
#else
 vO = position;
#endif
 
#include <beginnormal_vertex>
#include <skinbase_vertex>
#include <skinnormal_vertex>
#include <defaultnormal_vertex>
#include <begin_vertex>
 { vec3 q = position - uPC; transformed += uPD * exp(-dot(q, q) / (uPR * uPR)); }
#include <skinning_vertex>
#include <project_vertex>
#include <worldpos_vertex>
#include <shadowmap_vertex>
#ifdef USE_INSTANCING
 vW = (modelMatrix * instanceMatrix * vec4(transformed, 1.)).xyz;
#else
 vW = (modelMatrix * vec4(transformed, 1.)).xyz;
#endif
 vN = transformedNormal; vP = -mvPosition.xyz; if (pull > 0.) { vec4 c2 = projectionMatrix * vec4(mvPosition.xyz * (1. - pull / max(length(mvPosition.xyz), .2)), 1.); gl_Position.z = c2.z / c2.w * gl_Position.w; } }`, fragmentShader: `
precision highp float; layout(location = 0) out highp vec4 outC; layout(location = 1) out highp vec4 outG;
#include <common>
#include <packing>
#include <lights_pars_begin>
#include <shadowmap_pars_fragment>
in vec3 vO; in vec3 vN; in vec3 vP; in vec2 vU; in vec3 vW; uniform vec3 col, uShade, uTint, uRim, uDir; uniform float useMap, tones, useN, dark, cut, flat_, idv, inner, thr, solid, uRimAmt, lumLine, shiny, face, stencil, eyeZ, lineN, uni, under, hasTag, neckY; uniform sampler2D uTag; uniform vec3 box, eyeP, uniB, uniC; uniform vec4 uniY; uniform vec2 rep; uniform sampler2D uMap, uNor; uniform vec3 uLampP[6], uLampC[6]; uniform float uLampR[6]; uniform vec3 uDk; uniform vec4 mk[14]; uniform int mkN;
void main(){ float onFace = 0.; vec4 tx = vec4(1.); vec2 fq = (vO.xy - box.xy) / box.z; if (face > .5) { onFace = step(eyeZ - .055, vO.z) * step(0., fq.x) * step(fq.x, 1.) * step(0., fq.y) * step(fq.y, 1.); if (onFace > .5) tx = texture(uMap, fq); } else if (useMap > .5) tx = texture(uMap, vU * rep); float al = tx.a; if (al < cut) discard; vec3 base = col; if (face > .5) { if (onFace > .5) base = tx.rgb; } else if (useMap > .5 && stencil < .5) { vec3 c = tx.rgb; if (tones > .5) { float l = dot(c, vec3(.3, .59, .11)); float q = floor(l * tones + .5) / tones; c *= q / max(l, .001); } base *= c; }

 if (uni > .5 && under > .5) { float ax = abs(vO.x); if (ax < .16 && vO.y < neckY - .012 && vO.y > uniY.y) { base = uniC * 1.6; if (vO.y > neckY - .016) base = uniC * .4; } } else if (uni > .5) { float fr = step(.0, vO.z), ax = abs(vO.x); vec3 ink = vec3(.012, .008, .03); float px = fwidth(vO.y) * 1.3 + .0012; if (ax < uniY.w * 9. ) { if (vO.y > uniY.x - ax * .12) base = uniB; if (abs(vO.y - uniY.x + ax * .12) < px) base = ink; if (vO.y > uniY.y && fr > .5 && vO.y < uniY.x + .2) { if (abs(ax - .006) < px * .6) base = ink; } if (abs(vO.y - uniY.y) < uniY.z * .5) { base = uniC; if (fr > .5 && ax < .03) base = vec3(.42, .4, .45); } if (abs(abs(vO.y - uniY.y) - uniY.z * .5) < px) base = ink; vec2 pk = vec2(vO.x - .078, vO.y - uniY.x + .055); if (fr > .5) { if (abs(pk.x) < .046 && abs(pk.y) < .017) { base = hasTag > .5 ? texture(uTag, pk / vec2(.092, .034) + .5).rgb : uniC * .6; } } } }
 for (int i = 0; i < mkN; i++) { if (vO.z < .02) break; vec2 a = mk[i].xy, b = mk[i].zw, q = vec2(abs(vO.x), vO.y), d = b - a; float dd = max(dot(d, d), 1e-6), h = clamp(dot(q - a, d) / dd, 0., 1.), w = dd < 1e-5 ? .009 : .0045 * (1. - .75 * abs(h * 2. - 1.)); float px = fwidth(vO.y) * .8; base = mix(base, base * vec3(.42, .25, .34), smoothstep(w + px, w, length(q - a - d * h)) * (dd < 1e-5 ? .55 : .9)); }
 vec3 N = normalize(vN); if (!gl_FrontFacing) N = -N; vec3 Ng = N; if (useN > 0.) { vec3 t = texture(uNor, vU).xyz * 2. - 1.; t.xy *= useN; vec3 q0 = dFdx(-vP), q1 = dFdy(-vP); vec2 s0 = dFdx(vU), s1 = dFdy(vU); vec3 q1p = cross(q1, N), q0p = cross(N, q0); vec3 Tn = q1p * s0.x + q0p * s1.x, Bn = q1p * s0.y + q0p * s1.y; float d = max(dot(Tn, Tn), dot(Bn, Bn)); float sc = d == 0. ? 0. : inversesqrt(d); N = normalize(Tn * t.x * sc + Bn * t.y * sc + N * t.z); }
 vec3 Ld = normalize((viewMatrix * vec4(uDir, 0.)).xyz); float nl = dot(N, Ld), sh = 1.;
#if defined(USE_SHADOWMAP) && NUM_DIR_LIGHT_SHADOWS > 0
 sh = getShadow(directionalShadowMap[0], directionalLightShadows[0].shadowMapSize, directionalLightShadows[0].shadowIntensity, directionalLightShadows[0].shadowBias, directionalLightShadows[0].shadowRadius, vDirectionalShadowCoord[0]);
#endif
 float w = fwidth(nl) + .004, lit = smoothstep(thr - w, thr + w, nl) * smoothstep(.35, .65, sh); vec3 c = base * mix(mix(vec3(1.), uShade, dark), vec3(1.), lit) * uTint; 
 for (int i = 0; i < 6; i++) { vec3 D = uLampP[i] - vW; float a = 1. - clamp(length(D) / uLampR[i], 0., 1.); vec3 Dv = (viewMatrix * vec4(normalize(D), 0.)).xyz; a = a * a * (.35 + .65 * smoothstep(-.1, .5, dot(N, Dv))); c += base * uLampC[i] * a; }
 float dist = length(vP); vec3 E = normalize(vP); float rf = 1. - max(dot(E, Ng), 0.); c = mix(c, uRim, step(.66, rf) * smoothstep(.25, .5, Ng.x * -sign(Ld.x) + Ng.y * .3) * uRimAmt * .55 * (1. - flat_));
 if (shiny > 0.) { float s = pow(max(dot(reflect(-Ld, N), E), 0.), 24.); c = mix(c, vec3(1.), step(.5, s) * shiny); }
 c = mix(c, base, flat_); c *= mix(vec3(1.), vec3(.7, .75, 1.9) * uDk.z, smoothstep(uDk.x + uDk.y, uDk.x - uDk.y, vW.z)); outC = vec4(c, 1.); float ln = inner * (1. - onFace) * step(dist, 26.); outG = vec4(Ng.xy * .5 + .5, idv, .5 + .5 * ln * clamp(1. - lineN * .5, .05, 1.)); }` });
  Object.assign(m.uniforms, { uMap: { value: o.map || white }, uNor: { value: o.normalMap || white }, uTag: { value: o.tag || white }, uDir: SUN.dir, uShade: SUN.shade, uTint: SUN.tint, uRim: SUN.rim, uRimAmt: o.rim === 0 ? { value: 0 } : SUN.rimAmt, uLampP: SUN.lampP, uLampC: SUN.lampC, uLampR: SUN.lampR, uDk: SUN.dk }); return m; }
// a flat drawn character standing in the scene: a full-screen drawing shown at one depth
export const flat2d = tex => new T.ShaderMaterial({ glslVersion: T.GLSL3, side: T.DoubleSide, uniforms: { m: { value: tex }, res: { value: new T.Vector2() } }, vertexShader: 'void main(){ gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }', fragmentShader: 'precision highp float; layout(location = 0) out highp vec4 outC; layout(location = 1) out highp vec4 outG; uniform sampler2D m; uniform vec2 res; void main(){ vec4 c = texture(m, gl_FragCoord.xy / res); if (c.a < .5) discard; outC = vec4(c.rgb, 1.); outG = vec4(.5, .5, 0., 0.); }' });
// ---- the ink pass: silhouettes thick, folds and corners thin
export function inker(W, H, ss = 1) { const w = Math.round(W * ss), h = Math.round(H * ss), rt = new T.WebGLRenderTarget(w, h, { count: 2, type: T.UnsignedByteType, depthTexture: new T.DepthTexture(w, h, T.UnsignedIntType), minFilter: T.NearestFilter, magFilter: T.NearestFilter }); rt.textures[0].minFilter = rt.textures[0].magFilter = T.LinearFilter; const cam2 = new T.OrthographicCamera(-1, 1, 1, -1, 0, 1), sc = new T.Scene();
  const mat = new T.ShaderMaterial({ depthTest: false, depthWrite: false, transparent: true, blending: T.NoBlending, uniforms: { C: { value: rt.textures[0] }, G: { value: rt.textures[1] }, D: { value: rt.depthTexture }, px: { value: new T.Vector2(1 / w, 1 / h) }, lw: { value: 1.6 * ss }, near: { value: .1 }, far: { value: 100 }, ink: { value: new T.Color('#150f2b') } }, vertexShader: 'varying vec2 u; void main(){ u = uv; gl_Position = vec4(position.xy, 0., 1.); }', fragmentShader: `varying vec2 u; uniform sampler2D C, G, D; uniform vec2 px; uniform float lw, near, far; uniform vec3 ink;
 float dz(vec2 q){ float z = texture2D(D, q).x * 2. - 1.; return 2. * near * far / (far + near - z * (far - near)); }
 float edge(vec2 p, float r, out float inn){ vec4 g = texture2D(G, p); float z = dz(p), e = 0.; vec2 nxy = g.rg * 2. - 1.; float slope = max(sqrt(max(1. - dot(nxy, nxy), 0.)), .12); inn = 0.; for (int i = 0; i < 4; i++) { float a = float(i) * .7854 + .39; vec2 o = vec2(cos(a), sin(a)) * px * r; vec4 g1 = texture2D(G, p + o), g2 = texture2D(G, p - o); if (min(g1.a, g2.a) < .1) { if (max(texture2D(C, p + o).a * step(g1.a, .1), texture2D(C, p - o).a * step(g2.a, .1)) > .5) continue; } float z1 = dz(p + o), z2 = dz(p - o); float bend = abs(z1 + z2 - 2. * z) / z; e = max(e, step(.006 / slope, bend)); float la = min(min(g.a, g1.a), g2.a); float idd = max(step(.002, abs(g1.b - g.b)), step(.002, abs(g2.b - g.b))); inn = max(inn, idd * step(.51, la)); vec2 nn = abs(g1.rg - g2.rg); inn = max(inn, step((1. - (la - .5) * 2.) * 2., (nn.x + nn.y)) * step(.51, la)); } return e; }
 void main(){ vec4 c = texture2D(C, u); if (texture2D(G, u).a < .1 && c.a > .5) { gl_FragColor = sRGBTransferOETF(vec4(c.rgb, 1.)); return; } float i1, i2, a = 0., b = 0.; float s = lw * .33; a = (edge(u, lw, i1)); b = i1; float t; a = (a + edge(u + px * vec2(s, s * .4), lw, t)) ; b += t; a += edge(u + px * vec2(-s * .4, s), lw, t); b += t; a *= .3333; float bb = b * .3333; vec3 col = mix(c.rgb, min(ink, c.rgb * .5), max(a, bb * .92)); float al = max(c.a, a); gl_FragColor = vec4(col * al, al); 
 gl_FragColor.rgb = pow(max(gl_FragColor.rgb, 0.), vec3(1.)); gl_FragColor = sRGBTransferOETF(gl_FragColor); }` });
  sc.add(new T.Mesh(new T.PlaneGeometry(2, 2), mat)); return { rt, mat, w, h, draw(R, scene, cam) { mat.uniforms.near.value = cam.near; mat.uniforms.far.value = cam.far; R.setRenderTarget(rt); R.setClearColor(0, 0); R.clear(); R.render(scene, cam); R.setRenderTarget(null); R.render(sc, cam2); } }; }
