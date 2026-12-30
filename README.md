# Payment Error Analytics

![Sample metrics](preview.svg)

**Which failures deserve investigation first?**

The sample contains 100 attempts per provider. Two Atlas failures lack a usable code. They represent 2% of attempts and 20% of failures. Keep them visible when prioritizing instrumentation. Each retry counts as an attempt. Successful groups with zero failures are omitted.

## Run locally

Synthetic fixtures only. No packages or credentials required. Use Python 3.10+.

~~~sh
python analyze.py
python -m unittest -v
~~~

## Sample output

~~~text
Provider | Stage | Code | Hits | Attempts | Rate % | Failure mix %
Birch | Contract | INVALID | 12 | 100 | 12.0 | 80.0
Atlas | Refund | TIMEOUT | 8 | 100 | 8.0 | 80.0
Birch | Contract | UNAVAILABLE | 3 | 100 | 3.0 | 20.0
Atlas | Refund | Unknown | 2 | 100 | 2.0 | 20.0
~~~

## Data flow

~~~mermaid
flowchart LR
    A[Attempts] --> B[Normalize codes] --> C[Group failures] --> D[Rate and mix]
~~~
