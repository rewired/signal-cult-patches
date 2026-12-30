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

// Small fixed-width readout. Each glyph fits exactly in a float mantissa.
float pixel(vec2 u,float bits) {
    if (u.x<0. || u.x>=3. || u.y<0. || u.y>=5.) return 0.;
    return mod(floor(bits / exp2(3.*floor(u.y)+2.-floor(u.x))),2.);
}
float digit(float n) {
    if(n<0.5) return 31599.;
    if(n<1.5) return 11415.;
    if(n<2.5) return 29671.;
    if(n<3.5) return 29647.;
    if(n<4.5) return 23497.;
    if(n<5.5) return 31183.;
    if(n<6.5) return 31215.;
    if(n<7.5) return 29257.;
    if(n<8.5) return 31727.;
    if(n<9.5) return 31695.;
    return 0.;
}
float logo(vec2 u) { return pixel(u-vec2(0.0,0.),428.0) + pixel(u-vec2(4.0,0.),495.0) + pixel(u-vec2(8.0,0.),12067.0) + pixel(u-vec2(12.0,0.),495.0) + pixel(u-vec2(16.0,0.),428.0); }
float rateUnit(vec2 u) { return pixel(u-vec2(0.0,0.),27629.0) + pixel(u-vec2(4.0,0.),31716.0) + pixel(u-vec2(8.0,0.),24557.0); }
float beatUnit(vec2 u) { return pixel(u-vec2(0.0,0.),27566.0) + pixel(u-vec2(4.0,0.),31716.0) + pixel(u-vec2(8.0,0.),24557.0); }
float forwardTag(vec2 u) { return pixel(u-vec2(0.0,0.),31204.0) + pixel(u-vec2(4.0,0.),23549.0) + pixel(u-vec2(8.0,0.),27502.0); }
float reverseTag(vec2 u) { return pixel(u-vec2(0.0,0.),27629.0) + pixel(u-vec2(4.0,0.),31207.0) + pixel(u-vec2(8.0,0.),23402.0); }
float stopTag(vec2 u) { return pixel(u-vec2(0.0,0.),31183.0) + pixel(u-vec2(4.0,0.),29842.0) + pixel(u-vec2(8.0,0.),31599.0) + pixel(u-vec2(12.0,0.),31716.0); }
float barsTag(vec2 u) { return pixel(u-vec2(0.0,0.),27566.0) + pixel(u-vec2(4.0,0.),11245.0) + pixel(u-vec2(8.0,0.),27629.0) + pixel(u-vec2(12.0,0.),31183.0); }
float minusTag(vec2 u) { return pixel(u-vec2(0.0,0.),448.0); }
float plusTag(vec2 u) { return pixel(u-vec2(0.0,0.),1488.0); }

float number(vec2 u, float value, float count) {
    if (u.x<0. || u.x>=4.*count || u.y<0. || u.y>=5.) return 0.;
    float place = count-1.-floor(u.x*.25);
    float n = floor(floor(abs(value)+.5)/pow(10.,place));
    if(n<1. && place>0.) return 0.;
    return pixel(vec2(mod(u.x,4.),u.y),digit(mod(n,10.)));
}
vec3 readout(vec2 u, int k, vec3 tint) {
    float rpm = (iParam[k+1]-.5)*15000.;
    float mark = rpm<-.5 ? minusTag(u) : plusTag(u);
    vec3 label = vec3(.54,.67,.71);
    return tint*(mark + number(u-vec2(4.,0.),rpm,4.)) +
           label*rateUnit(u-vec2(22.,0.)) +
           tint*number(u-vec2(37.,0.),64.*iParam[k+3],2.) +
           label*barsTag(u-vec2(47.,0.));
}
void mainImage(out vec4 fragColor, in vec2 fragCoord) {
    vec2 p = (fragCoord-.5*iResolution.xy)/iResolution.y;
    p *= max(1.0,1.64*iResolution.y/iResolution.x);
    vec3 c = vec3(.022,.036,.051) * (1.3-.67*length(p));
    vec2 grid = abs(fract(p*24.0+.5)-.5);
    c += vec3(.045,.065,.078)*disc(length(grid),.026,.018);
    vec2 q = abs(p);
    c += vec3(.16,.19,.21)*disc(abs(q.y-.414*q.x),.001,.002)*disc(q.x,.57,.002);
    vec3 copper = vec3(1.,.51,.27), jade = vec3(.09,.91,.77), red = vec3(1.,.22,.25);
    c = wheel(c,p,.297,0,red);
    int side = p.x < 0.0 ? 0 : 1;
    int row = p.y > 0.0 ? 0 : 2;
    int id = 1+side+row;
    vec3 accent = row==side*2?copper:jade;
    vec2 local = p-vec2(side==0?-.568:.568,row==0?.255:-.182);
    c = wheel(c,local,.17,id,accent);
    if(abs(local.y+.225)<.02 && abs(local.x)<.22)
        c += readout(vec2(local.x,local.y+.225)/.0064+vec2(31.,2.5),id*8,accent);
    if(abs(p.y+.365)<.022)
        c += readout(vec2(p.x,p.y+.365)/.007+vec2(31.,2.5),0,red);
    if(abs(p.y-.419)<.04)
        c += vec3(.87,.94,.93)*logo(vec2(p.x,p.y-.419)/.014+vec2(9.5,2.5));
    float rpm = (iParam[1]-.5)*15000.;
    // At 1:16 with eighth-note clocking each quarter spans 32 shaft turns.
    if(abs(p.y+.439)<.032) {
        vec2 u = vec2(p.x,p.y+.439)/.009+vec2(21.,2.5);
        c += vec3(.88,.96,.96)*(number(u,abs(rpm)/32.,3.)+beatUnit(u-vec2(14.,0.)));
        u.x -= 30.;
        c += red*(abs(rpm)<.5 ? stopTag(u) : rpm<0. ? reverseTag(u) : forwardTag(u));
    }
    fragColor = vec4(c,1.);
}
