// WhiteNotes N.º 037 · BlackMint · Saldos de todas las empresas en una sola tabla
// Lee una carpeta con un archivo CSV por empresa: Empresa;Cuenta;Nombre;Debe;Haber
// Requiere en el libro la tabla Cuentas, con las columnas Cuenta y Grupo, y la celda con nombre Carpeta.
let
    Ruta = Excel.CurrentWorkbook(){[Name = "Carpeta"]}[Content]{0}[Column1],
    Archivos = Table.SelectRows(Folder.Files(Ruta), each Text.Lower([Extension]) = ".csv"),
    Leer = (archivo as binary) as table =>
        Table.PromoteHeaders(
            Csv.Document(archivo, [Delimiter = ";", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
            [PromoteAllScalars = true]
        ),
    Unidos = Table.Combine(List.Transform(Archivos[Content], Leer)),
    Tipos = Table.TransformColumnTypes(
        Unidos,
        {{"Empresa", type text}, {"Cuenta", type text}, {"Nombre", type text}, {"Debe", type number}, {"Haber", type number}},
        "en-US"
    ),
    ConSaldo = Table.AddColumn(Tipos, "Saldo", each [Debe] - [Haber], type number),
    // Cuentas que llegan en un archivo y no están en el plan común
    Plan = Table.TransformColumnTypes(Excel.CurrentWorkbook(){[Name = "Cuentas"]}[Content], {{"Cuenta", type text}}),
    ConGrupo = Table.NestedJoin(ConSaldo, {"Cuenta"}, Plan, {"Cuenta"}, "Plan", JoinKind.LeftOuter),
    Abierto = Table.ExpandTableColumn(ConGrupo, "Plan", {"Grupo"}, {"Grupo"}),
    Marcado = Table.ReplaceValue(Abierto, null, "FUERA DEL PLAN", Replacer.ReplaceValue, {"Grupo"}),
    Reducido = Table.SelectColumns(Marcado, {"Empresa", "Cuenta", "Nombre", "Grupo", "Saldo"}),
    // Una columna por empresa, lista para la hoja Saldos
    Ancho = Table.Pivot(Reducido, List.Distinct(Reducido[Empresa]), "Empresa", "Saldo", List.Sum),
    Ordenado = Table.Sort(Ancho, {{"Cuenta", Order.Ascending}})
in
    Ordenado
