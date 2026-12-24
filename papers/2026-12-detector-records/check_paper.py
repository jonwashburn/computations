"""Compare tables, digits, provenance labels and directions to a fresh calculation."""
import csv
from fractions import Fraction as F
import hashlib
import re
from pathlib import Path
import consistency
import diagnostics
import model as m

SOURCE = '00910b33f1bbf118c5a19979285074909c6a402f9bb0a53b9392cd41f4284166'
TABLE = re.compile(r'\\midrule\n(.*?)\\bottomrule',re.S)


def dollar(x):
    return '$'+str(x)+'$'


def row(*columns):
    return ' & '.join(columns)+r'\\'+'\n'


def fmt_area(x):
    return ['0',r'\pi/2',r'\pi'][x]


def table_text():
    groups = {name:rows for name,_,rows in m.tables()}
    clocks = masks = controls = echo = ''
    for tag,v,t0,t1,u0,u1,first in groups['windows.csv']:
        clocks += row(dollar(('+' if v>0 else '')+str(v)),dollar(f'[{t0},{t1}]'),
                      dollar(f'[{u0},{u1}]'),first)
    for tag,label,*values in groups['masks.csv']:
        masks += row(label,*map(dollar,values))
    for name,seq in m.controls():
        areas = r',\ '.join(f'({fmt_area(a)},{fmt_area(b)})' for a,b in seq)
        controls += row(name,dollar(areas),dollar('3k' if len(seq)==3 else 1))
    for tag,name,count,p,_,q in groups['echo.csv']:
        echo += row(name,dollar(count),dollar(p),dollar(q))
    return [clocks,masks,controls,echo]


def check_results(folder):
    tables = list(m.tables())+[('crosschecks.csv',['quantity','value'],consistency.crosschecks())]
    tables.append(('diagnostics.csv',['quantity','value'],diagnostics.all_rows()))
    for name,columns,rows in tables:
        with (folder/name).open(newline='',encoding='utf8') as stream:
            actual = list(csv.reader(stream))
        reference = [['provenance',*columns]]+[[str(v) for v in r] for r in rows]
        if actual != reference:
            raise ValueError('Regenerated data disagree with '+name)


def check_text(text, verify_hash=True):
    if TABLE.findall(text)!=table_text() or text.count(r'\begin{tabular}')!=4:
        raise ValueError('Table entries, signs, row order or rounding')
    p, rows, s, r, err, gap = m.examples()
    den = m.chebyshev(2,2)
    integers = [q*den for q in p]
    power = '('+','.join(map(str,integers))+')/'+str(den)
    alt = '('+''.join(('-' if i%2==0 else '+')+str(q) for i,q in enumerate(integers))+')'
    if s!=F(1,10**5) or r!=F(1,2) or s+r>=1 or gap<=F(919,1000):
        raise ValueError('Example assumptions')
    values = [r'\calc\ Windows from (\ref{eq:clock}) for $L=5$, $d=2$, $b^0=0$.',
              r'\calc\ Joint probabilities',r'\given\ Control sequence',
              r'\calc\ Set $S=1/3$ and $n=2$. Then $\zeta=2$, $T_2(\zeta)='+str(den)+'$',
              'powers are '+dollar(power), 'add to '+dollar(sum(p)),
              dollar(alt+'/'+str(den)+'='+str(m.zero_delay(p))),
              r'Use speeds $-1/3$ and $+1/3$',r'\calc\ Decimals rounded to six places',
              r'\assumed\ Set $s=10^{-5}$ and $r='+str(r)+r'$. Then $s+r<\pi/3$.',
              r'change the delay to $y=2\pi/3$', r'$y>S\pi$',
              r'$|h|=(3+2)/'+str(den)+'='+str(p[1]+p[0])+'$',
              'One ideal exchange pair gives B probability '+dollar(m.before_arrival(p)),
              r'\calc\ At eight slots (\ref{eq:width}) gives error at most '+dollar(m.decimal(err,5)),
              'positive-width gap exceeds '+dollar(m.decimal(gap,3))+'.']
    signs = [r's=b^0+\gamma(t-vx)',r'$vL<-d$',r'$vL>d$',r'(-p-r(h),\ p,\ r(h))',
             r'\mathbf1_{z=0}\,\mathbf1_{o'+"'"+r'=o}', r'\overline{g_j} f_j\,\ee^{\ii j(\pi-y)}',
             r'\rho_n=\sin(\pi S_n/2)',r'R_n=\frac{1}{T_n(\zeta_n)}',r'N_n R_n\longrightarrow 0',
             r'4R\sum_{\ell}|\alpha_\ell\beta_\ell|',r'\le 4R N M_0^2',
             r'$N R\ge\delta>0$',r'\min(\delta/32,1/16)',r'$w=|h(y)|>R/2$',
             r'0,\qquad \sin^2((4k+1)\vartheta)',r'8smJ<a_*^2/4',r's+r<S\pi-|y|',
             r'\sin^2(\sqrt2\,t)/2',r'\pi^{-3}\ee^{-\epsilon\kappa}',
             r'D_i+\overline{D_j}-[Y_i,Y_j]',r'+[X,Y_i-Y_j]-[Y_i-Y_j,X]',
             r'-[Y_i-Y_h,Y_j-Y_h]',r'v_-L<-d',r'v_+L>d',r'p_{\epsilon,v_+}(o)\big)=0',
             r'-\frac{1}{\pi}\,G_\epsilon',r'Q-\epsilon^2-2\ii\epsilon\Delta^0',
             r'\abs{G_\epsilon-1/Q}\le',r'\frac{\epsilon^2+2\epsilon d}{\eta^2}',
             r'\exp(C_\epsilon/\pi)',r'\ee^{-\ii\varphi} F',r'$|1+z|^2/4$']
    signs.extend([r'Fix any finite $M_0\ge\pi$',r'|\alpha|,|\beta|\le M_0',
                  r'$\nu=\sqrt{\zeta^2-1}$',r'z\zeta&z\nu\\ \nu&\zeta',
                  r'The drives conserve the number of excitations.',
                  r'Fix the splitting amplitudes',r'distinct orthogonal input',
                  r'The labels contribute no extra current to the light law.',r'Compare two clock orders for one laboratory experiment.',
                  r'We use the probabilities at positive damping',r'$\sin x\ge2x/\pi$',
                  r'|z|=1',r'$\gamma(2+v)\Delta$',r'\tfrac12\big(1+\Re'])
    for phrase in values+signs:
        if phrase not in text:
            raise ValueError('Unexpected statement or value: '+phrase)
    if verify_hash and hashlib.sha256(text.encode('utf8')).hexdigest()!=SOURCE:
        raise ValueError('Unreviewed change outside the explicit checks')


def check_diagnostic_rows(folder, note):
    with (folder/'diagnostics.csv').open(newline='',encoding='utf8') as stream:
        data = {row['quantity']:row['value'] for row in csv.DictReader(stream)
                if row['provenance']=='[Calculated]'}
    rows = []
    for damping in ['1','0.5','0.25']:
        prefix = 'damping_'+damping+'_grid_256_'
        fields = ['A_first_in_phase','B_first_in_phase','factor_real','factor_imag']
        rows.append('| '+' | '.join([damping]+[data[prefix+s] for s in fields])+' |')
    labels = '| Damping | A first | B first | Real part | Imaginary part |'
    if [s for s in note.splitlines() if s.startswith('| ')] != [labels]+rows:
        raise ValueError('README diagnostic table')
    if ('At the three positive damping values 1, 1/2 and 1/4 set the additional phases to zero.' not in note
            or '[Calculated] With 256 time panels' not in note):
        raise ValueError('README assumptions')


def check(directory):
    root=Path(directory)
    check_results(root)
    check_diagnostic_rows(root,(root/'README.md').read_text(encoding='utf8'))
    check_text((root/'main.tex').read_bytes().decode('utf8'))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Use an unoptimized interpreter')
    check('.')
    print(m.CALC, 'All four tables, README comparison, example digits, numerical bounds and source match.')
