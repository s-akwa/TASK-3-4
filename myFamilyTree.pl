% ── FACTS:
 parent(Parent, Child) 
parent(james, robert).
parent(james, susan).
parent(mary, robert).
parent(mary, susan).
parent(robert, david).
parent(robert, lisa).
parent(susan, kevin).
parent(susan, emma).
parent(patricia, david).
parent(patricia, lisa).
parent(michael, kevin).
parent(michael, emma).

% ── Gender Facts 
male(james).
male(robert).
male(david).
male(kevin).
male(michael).
female(mary).
female(susan).
female(lisa).
female(emma).
female(patricia).

% ── RULES 

% Father and Mother
father(X, Y) :- parent(X, Y), male(X).
mother(X, Y) :- parent(X, Y), female(X).

% Grandparent
grandparent(X, Z) :- parent(X, Y), parent(Y, Z).
grandfather(X, Z) :- grandparent(X, Z), male(X).
grandmother(X, Z) :- grandparent(X, Z), female(X).

% Grandchild
grandchild(X, Z) :- grandparent(Z, X).

% Sibling
sibling(X, Y) :- parent(Z, X), parent(Z, Y), X \= Y.
brother(X, Y) :- sibling(X, Y), male(X).
sister(X, Y)  :- sibling(X, Y), female(X).

% Uncle and Aunt
uncle(X, Y) :- sibling(X, Z), parent(Z, Y), male(X).
aunt(X, Y)  :- sibling(X, Z), parent(Z, Y), female(X).

% Cousin
cousin(X, Y) :-
    parent(P1, X),
    parent(P2, Y),
    sibling(P1, P2),
    X \= Y.