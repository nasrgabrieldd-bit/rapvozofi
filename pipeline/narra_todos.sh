for f in roteiros/*.json; do v=$(basename $f .json); mkdir -p out/$v; python3 narracao.py $f out/$v/narracao 2>&1 | tail -1 | sed "s/^/$v /"; done
echo FIM
