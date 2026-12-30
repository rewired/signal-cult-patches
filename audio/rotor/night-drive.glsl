// Night Drive VIS | one eight-channel gearbox VIS bank per disc.
// PHASE, RPM, ENERGY, BARS, WIDTH, ANGLE, GAP, POLES. All 0..10 V.
const float turn = 6.28318530718;
float disc(float d, float r, float aa) {
    return 1.0 - smoothstep(r-aa, r+aa, d);
}
float band(float d, float r, float w, float aa) {
    return disc(abs(d-r), w, aa);
}
vec3 wheel(vec3 bg, vec2 p, float radius, int id, vec3 tint) {
    p /= radius;
    float d = length(p);
    if (d > 1.28) return bg;
    float aa = 1.1 / (iResolution.y * radius);
    int k = id*8;
    float phase = iParam[k];
    float rpm = 2.0*iParam[k+1]-1.0;
    float fuel = sqrt(max(iParam[k+2], 0.0));
    float bars = max(1.0,floor(iParam[k+3]*64.0+.5));
    float duty = iParam[k+4];
    float receiver = iParam[k+5]-.5;
    float gap = iParam[k+6];
    float poles = floor(iParam[k+7]*64.0+.5);
    float a = atan(p.x,p.y+0.00001)/turn;
    float v = fract(a-phase+.5)-.5;
    float trail = fract((phase-a)*(rpm < 0.0 ? -1.0 : 1.0));
    float hot = min(1.0,abs(rpm)*3.0);
    float shine = pow(abs(cos(turn*(a+.12))),8.0);
    vec3 steel = vec3(.51,.62,.65);
    vec3 c = mix(bg,vec3(.012,.017,.024),disc(d,1.02,aa));
    c += steel * (.22+.38*shine) * band(d,.985,.008,aa);
    c += steel * (.12+.15*shine) * band(d,.76,.012,aa);
    float ticks = abs(fract(48.0*a+.5)-.5);
    c += steel * .6 * band(d,.914,.026,aa) * disc(ticks,.07,aa*8.0);
    c += tint * band(d,.836,.016,aa) * (.08 + .9*disc(abs(a),.5*abs(rpm),aa));
    c += tint * (.2+hot) * exp(-trail*8.0) * band(d,.675,.075,aa);
    c += steel * (.07+.18*shine) * disc(d,.56,aa);
    // Optical sectors use the same zero at twelve o'clock as the panel.
    float sector = abs(fract(v*bars+.5)-.5);
    float edge = aa*bars/(turn*max(.24,d));
    float detail = smoothstep(.5,2.,min(duty,1.-duty)/edge);
    float ink = mix(duty,disc(sector,.5*duty,edge),detail);
    vec3 paint = mix(mix(steel,tint,.28),tint,disc(abs(v)*bars,.5,edge));
    c += paint * (.43+.52*fuel) * band(d,.435,.145,aa) * ink;
    float pole = abs(fract(v*poles+.5)-.5);
    c += steel * .52 * band(d,.235,.018,aa) * disc(pole,.20,aa*poles/.15/turn);
    // The sensor sits outside the disc. Its distance follows the IR gap.
    float ir = abs(fract(a-receiver+.5)-.5)*turn*d;
    float height = d-(.955+.12*gap);
    c += tint * disc(ir,clamp(height*.68,0.,.068),aa)*band(height,.05,.05,aa);
    c += tint * band(d,.265,.014,aa) * (.4+fuel);
    c += tint * (.13+fuel) * exp(-8.0*d);
    c += steel * (.55+.42*shine) * disc(d,.096,aa);
    c += tint * 1.5 * disc(length(p-.689*vec2(sin(turn*phase),cos(turn*phase))),.04,aa);
    return c;
}
void mainImage(out vec4 fragColor, in vec2 fragCoord) {
    vec2 p = (fragCoord-.5*iResolution.xy)/iResolution.y;
    p *= max(1.0,1.64*iResolution.y/iResolution.x);
    vec3 c = vec3(.022,.036,.051) * (1.3-.67*length(p));
    vec2 grid = abs(fract(p*24.0+.5)-.5);
    c += vec3(.045,.065,.078)*disc(length(grid),.026,.018);
    vec2 q = abs(p);
    float rail = abs(q.y-.452*q.x);
    c += vec3(.16,.19,.21)*disc(rail,.001,.002)*disc(q.x,.57,.002);
    vec3 copper = vec3(1.,.51,.27), jade = vec3(.09,.91,.77);
    c = wheel(c,p,.337,0,vec3(1.,.18,.24));
    int side = p.x < 0.0 ? 0 : 1;
    int row = p.y > 0.0 ? 0 : 2;
    c = wheel(c,p-sign(p)*vec2(.558,.252),.214,1+side+row,row==side*2?copper:jade);
    fragColor = vec4(c,1.);
}
