from flask import Flask, request, render_template_string, redirect, url_for
import math

app = Flask(__name__)

HTML = '''
<!doctype html>
<html lang="pt-br">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Calculadora Bonita — Flask</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <style>
    /* Pequenas customizações */
    body { background: linear-gradient(180deg,#08122a 0%, #071022 60%); }
    .glass { backdrop-filter: blur(6px); background: rgba(255,255,255,0.04); }
    .fancy-btn { transition: transform .12s ease, box-shadow .12s ease; }
    .fancy-btn:hover { transform: translateY(-4px); box-shadow: 0 10px 30px rgba(0,0,0,0.4); }
    .result { font-variant-numeric: tabular-nums; }
  </style>
</head>
<body class="min-h-screen flex items-center justify-center p-6 text-slate-100">
  <div class="w-full max-w-3xl">
    <div class="glass rounded-2xl p-8 shadow-2xl border border-white/6">
      <div class="flex items-center justify-between mb-6">
        <div>
          <h1 class="text-3xl font-extrabold">Calculadora Bonita</h1>
          <p class="text-slate-300 mt-1">Operações básicas — soma, subtração, multiplicação, divisão e potência.</p>
        </div>
        <div class="text-right">
          <span class="inline-block px-3 py-1 rounded-full text-sm bg-gradient-to-r from-emerald-400/20 to-sky-400/10 text-emerald-300 border border-emerald-600/15">Feito com Flask + Tailwind</span>
        </div>
      </div>

      <form method="post" action="/calc" class="grid grid-cols-1 md:grid-cols-3 gap-4 items-end">
        <div>
          <label class="text-sm text-slate-300">Número 1</label>
          <input name="a" type="text" inputmode="decimal" placeholder="Ex: 12.5" value="{{a}}" class="mt-2 w-full rounded-lg border border-white/8 bg-white/3 px-4 py-3 focus:outline-none focus:ring-2 focus:ring-sky-400" required />
        </div>

        <div>
          <label class="text-sm text-slate-300">Operação</label>
          <select name="op" class="mt-2 w-full rounded-lg border border-white/8 bg-white/3 px-4 py-3">
            <option value="add" {{'selected' if op=='add' else ''}}>+</option>
            <option value="sub" {{'selected' if op=='sub' else ''}}>−</option>
            <option value="mul" {{'selected' if op=='mul' else ''}}>×</option>
            <option value="div" {{'selected' if op=='div' else ''}}>÷</option>
            <option value="pow" {{'selected' if op=='pow' else ''}}>^ (potência)</option>
            <option value="mod" {{'selected' if op=='mod' else ''}}>% (mod)</option>
          </select>
        </div>

        <div>
          <label class="text-sm text-slate-300">Número 2</label>
          <input name="b" type="text" inputmode="decimal" placeholder="Ex: 3" value="{{b}}" class="mt-2 w-full rounded-lg border border-white/8 bg-white/3 px-4 py-3 focus:outline-none focus:ring-2 focus:ring-sky-400" required />
        </div>

        <div class="md:col-span-3 flex gap-3 mt-2">
          <button type="submit" class="fancy-btn inline-flex items-center gap-2 px-5 py-3 rounded-xl bg-gradient-to-r from-emerald-500 to-sky-500 font-semibold shadow-lg">Calcular</button>
          <a href="/" class="inline-flex items-center gap-2 px-4 py-3 rounded-xl border border-white/8">Resetar</a>
          <div class="ml-auto text-slate-400 text-sm pt-2">Resultado atual:</div>
        </div>

      </form>

      <div class="mt-6">
        {% if error %}
          <div class="rounded-lg p-4 bg-red-900/40 border border-red-700 text-red-100">{{error}}</div>
        {% endif %}

        {% if result is not none %}
          <div class="mt-3 rounded-xl p-6 bg-gradient-to-br from-white/4 to-white/2 border border-white/8 shadow-inner">
            <div class="flex items-baseline justify-between gap-4">
              <div>
                <div class="text-slate-300 text-sm">Operação</div>
                <div class="text-2xl font-bold result">{{display}}</div>
              </div>
              <div class="text-right">
                <div class="text-slate-300 text-sm">Valor</div>
                <div class="text-3xl font-extrabold text-emerald-300">{{result}}</div>
              </div>
            </div>

            {% if history %}
              <div class="mt-4 text-slate-400 text-sm">
                Histórico (últimas {{history|length}}):
                <ul class="mt-2 space-y-1">
                  {% for h in history %}
                    <li class="text-xs text-slate-300">{{h}}</li>
                  {% endfor %}
                </ul>
              </div>
            {% endif %}
          </div>
        {% endif %}
      </div>

    </div>

    <p class="text-center text-slate-500 text-sm mt-4">Dúvidas? Peça novas funcionalidades (ex.: histórico persistente, validação avançada, docker).</p>
  </div>
</body>
</html>
'''

# Simples histórico em memória (por sessão do servidor). Em produção, troque por DB/Redis.
HISTORY = []
MAX_HISTORY = 6

@app.route('/', methods=['GET'])
def index():
    return render_template_string(HTML, result=None, error=None, history=list(reversed(HISTORY)), a='', b='', op='add', display='')

@app.route('/calc', methods=['POST'])
def calc():
    a_raw = request.form.get('a', '').strip()
    b_raw = request.form.get('b', '').strip()
    op = request.form.get('op', 'add')

    # Validação básica — aceita números com vírgula ou ponto
    def parse_num(s):
        s = s.replace(',', '.')
        return float(s)

    try:
        a = parse_num(a_raw)
        b = parse_num(b_raw)
    except Exception:
        return render_template_string(HTML, result=None, error='Por favor, forneça números válidos (ex: 12.5 ou 3).', history=list(reversed(HISTORY)), a=a_raw, b=b_raw, op=op, display='')

    try:
        if op == 'add':
            res = a + b
            disp = f"{a} + {b}"
        elif op == 'sub':
            res = a - b
            disp = f"{a} - {b}"
        elif op == 'mul':
            res = a * b
            disp = f"{a} × {b}"
        elif op == 'div':
            if b == 0:
                raise ZeroDivisionError('Divisão por zero')
            res = a / b
            disp = f"{a} ÷ {b}"
        elif op == 'pow':
            res = math.pow(a, b)
            disp = f"{a} ^ {b}"
        elif op == 'mod':
            res = a % b
            disp = f"{a} % {b}"
        else:
            return render_template_string(HTML, result=None, error='Operação desconhecida.', history=list(reversed(HISTORY)), a=a_raw, b=b_raw, op=op, display='')

    except ZeroDivisionError:
        return render_template_string(HTML, result=None, error='Erro: divisão por zero não é permitida.', history=list(reversed(HISTORY)), a=a_raw, b=b_raw, op=op, display='')
    except Exception as e:
        return render_template_string(HTML, result=None, error=f'Erro no cálculo: {e}', history=list(reversed(HISTORY)), a=a_raw, b=b_raw, op=op, display='')

    # Formata resultado para tirar .0 desnecessário
    if abs(res - int(res)) < 1e-12:
        res_display = str(int(res))
    else:
        res_display = f"{res:.12g}"

    # Atualiza histórico local
    entry = f"{disp} = {res_display}"
    HISTORY.append(entry)
    if len(HISTORY) > MAX_HISTORY:
        HISTORY.pop(0)

    return render_template_string(HTML, result=res_display, error=None, history=list(reversed(HISTORY)), a=a_raw, b=b_raw, op=op, display=disp)

if __name__ == '__main__':
    app.run(debug=True)
