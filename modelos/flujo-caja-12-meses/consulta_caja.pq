// Ventas de cada mes y cuánto se cobró en el mismo mes, uno, dos, tres y cuatro o más meses después.
// Carga el resultado en la hoja Historia, desde B6.
let
    Carpeta = Excel.CurrentWorkbook(){[Name = "CarpetaDatos"]}[Content]{0}[Column1],
    Leer = (archivo as text) as table =>
        Table.PromoteHeaders(
            Csv.Document(File.Contents(Carpeta & "\" & archivo), [Delimiter = ",", Encoding = 65001]),
            [PromoteAllScalars = true]
        ),
    Facturas = Table.TransformColumnTypes(
        Leer("facturas.csv"),
        {{"Factura", type text}, {"Fecha", type date}, {"Monto", type number}},
        "en-US"
    ),
    Cobros = Table.TransformColumnTypes(
        Leer("cobros.csv"),
        {{"Factura", type text}, {"FechaCobro", type date}, {"Cobrado", type number}},
        "en-US"
    ),
    ConMes = Table.AddColumn(Facturas, "Mes", each Date.StartOfMonth([Fecha]), type date),
    Ventas = Table.Group(ConMes, {"Mes"}, {{"Ventas", each List.Sum([Monto]), type number}}),
    Unida = Table.ExpandTableColumn(
        Table.NestedJoin(Cobros, {"Factura"}, ConMes, {"Factura"}, "F", JoinKind.Inner),
        "F", {"Mes"}
    ),
    ConAtraso = Table.AddColumn(
        Unida,
        "Atraso",
        each
            "Cobrado"
                & Text.From(
                    List.Min({
                        4,
                        (Date.Year([FechaCobro]) - Date.Year([Mes])) * 12 + Date.Month([FechaCobro]) - Date.Month([Mes])
                    })
                ),
        type text
    ),
    Columnas = {"Cobrado0", "Cobrado1", "Cobrado2", "Cobrado3", "Cobrado4"},
    Pivote = Table.Pivot(
        Table.SelectColumns(ConAtraso, {"Mes", "Atraso", "Cobrado"}),
        Columnas, "Atraso", "Cobrado", List.Sum
    ),
    Junta = Table.ExpandTableColumn(
        Table.NestedJoin(Ventas, {"Mes"}, Pivote, {"Mes"}, "C", JoinKind.LeftOuter),
        "C", Columnas
    ),
    SinVacios = Table.ReplaceValue(Junta, null, 0, Replacer.ReplaceValue, Columnas),
    ConPendiente = Table.AddColumn(
        SinVacios,
        "Pendiente",
        each [Ventas] - List.Sum(Record.ToList(Record.SelectFields(_, Columnas))),
        type number
    ),
    Salida = Table.Sort(ConPendiente, {{"Mes", Order.Ascending}})
in
    Salida
