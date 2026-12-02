for f in roteiros/rv_bronx_001.json roteiros/rv_bronx_002.json roteiros/rv_faixa_001.json roteiros/rv_faixa_002.json roteiros/rv_mulheres_001.json roteiros/rv_mulheres_002.json roteiros/rv_mulheres_003.json roteiros/rv_quebrada_001.json roteiros/rv_quebrada_002.json roteiros/rv_raiz_002.json roteiros/rv_raiz_003.json roteiros/rv_sabia_001.json roteiros/rv_sabia_002.json roteiros/rv_sabia_003.json; do
 v=$(basename $f .json)
 while [ ! -f out/$v/narracao_tempos.json ]; do sleep 10; done
 sleep 2; cp out/$v/narracao.wav out/$v/$v.wav
 python3 render2.py $f out/$v/narracao_tempos.json /home/claude/entrega2 out/$v/$v > out/$v/render.log 2>&1 && echo "$v ok" || echo "$v ERRO"
done
echo FIM
