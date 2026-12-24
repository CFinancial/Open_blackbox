// Balanza de mayo y mapeo de cuentas a líneas del balance.
// Carga el resultado en la hoja Apertura, desde B6.
let
    Carpeta = Excel.CurrentWorkbook(){[Name = "CarpetaDatos"]}[Content]{0}[Column1],
    Leer = (archivo as text) as table =>
        Table.PromoteHeaders(
            Csv.Document(File.Contents(Carpeta & "\" & archivo), [Delimiter = ",", Encoding = 65001]),
            [PromoteAllScalars = true]
        ),
    Balanza = Table.TransformColumnTypes(
        Leer("balanza_mayo.csv"),
        {{"Cuenta", type text}, {"Nombre", type text}, {"Debe", type number}, {"Haber", type number}},
        "en-US"
    ),
    Mapeo = Table.Distinct(
        Table.TransformColumnTypes(Leer("mapeo.csv"), {{"Cuenta", type text}, {"Linea", type text}}),
        {"Cuenta"}
    ),
    Unida = Table.NestedJoin(Balanza, {"Cuenta"}, Mapeo, {"Cuenta"}, "M", JoinKind.LeftOuter),
    ConLinea = Table.ExpandTableColumn(Unida, "M", {"Linea"}),
    SinMapeo = Table.ReplaceValue(ConLinea, null, "SIN MAPEO", Replacer.ReplaceValue, {"Linea"}),
    ConSaldo = Table.AddColumn(SinMapeo, "Saldo", each [Debe] - [Haber], type number),
    Salida = Table.SelectColumns(ConSaldo, {"Cuenta", "Nombre", "Saldo", "Linea"})
in
    Salida
